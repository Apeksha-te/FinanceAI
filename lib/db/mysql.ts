import fs from "fs";
import net from "net";
import path from "path";
import { spawn } from "child_process";
import mysql, { type PoolConnection, type ResultSetHeader, type RowDataPacket } from "mysql2/promise";

type SqlValue = string | number | boolean | null | Date | Buffer;

const globalForMysql = globalThis as typeof globalThis & {
  financeMysqlPool?: mysql.Pool;
  financeMysqlStartPromise?: Promise<boolean>;
};

const DEFAULT_MYSQLD_PATH = "C:/Program Files/MySQL/MySQL Server 8.4/bin/mysqld.exe";

export function getDatabaseConfig() {
  return {
    host: process.env.DB_HOST?.trim() || "127.0.0.1",
    port: Number(process.env.DB_PORT?.trim() || "3307"),
    user: process.env.DB_USER?.trim() || "root",
    password: process.env.DB_PASSWORD?.trim(),
    database: process.env.DB_NAME?.trim() || "financeai",
  };
}

export function getDatabaseDiagnostics() {
  const { host, port, database } = getDatabaseConfig();
  return {
    host,
    port,
    database,
  };
}

function isPortOpen(host: string, port: number, timeoutMs = 500): Promise<boolean> {
  return new Promise((resolve) => {
    const socket = net.connect({ host, port });
    const done = (open: boolean) => {
      socket.removeAllListeners();
      socket.destroy();
      resolve(open);
    };
    socket.setTimeout(timeoutMs);
    socket.once("connect", () => done(true));
    socket.once("timeout", () => done(false));
    socket.once("error", () => done(false));
  });
}

async function startLocalMysqlIfNeeded(): Promise<boolean> {
  const { host, port } = getDatabaseConfig();
  if (await isPortOpen(host, port)) return true;

  if (!["127.0.0.1", "localhost"].includes(host.toLowerCase())) {
    return false;
  }

  const mysqldPath = process.env.MYSQLD_PATH?.trim() || DEFAULT_MYSQLD_PATH;
  const iniPath = path.resolve(process.cwd(), "database", "FinanceAI-my.ini");
  if (!fs.existsSync(mysqldPath) || !fs.existsSync(iniPath)) {
    return false;
  }

  if (!globalForMysql.financeMysqlStartPromise) {
    globalForMysql.financeMysqlStartPromise = (async () => {
      try {
        console.info(`[DB] MySQL not listening on ${host}:${port}; starting local MySQL server...`);
        const child = spawn(mysqldPath, [`--defaults-file=${iniPath}`], {
          detached: true,
          stdio: "ignore",
          windowsHide: true,
        });
        child.unref();

        const deadline = Date.now() + 12000;
        while (Date.now() < deadline) {
          if (await isPortOpen(host, port, 400)) {
            console.info(`[DB] Local MySQL server ready on ${host}:${port}`);
            return true;
          }
          await new Promise((resolve) => setTimeout(resolve, 150));
        }
        return false;
      } catch (error) {
        console.error("[DB] Failed to auto-start local MySQL:", error instanceof Error ? error.message : error);
        return false;
      } finally {
        globalForMysql.financeMysqlStartPromise = undefined;
      }
    })();
  }

  return globalForMysql.financeMysqlStartPromise;
}

function resetPool() {
  const existing = globalForMysql.financeMysqlPool;
  globalForMysql.financeMysqlPool = undefined;
  if (existing) {
    void existing.end().catch(() => { });
  }
}

function getErrorCode(error: unknown): string {
  if (!error || typeof error !== "object") return "";
  const candidate = error as { code?: unknown; message?: unknown };
  if (typeof candidate.code === "string") return candidate.code;
  if (typeof candidate.message === "string") {
    const match = candidate.message.match(/(ECONNREFUSED|ECONNRESET|ETIMEDOUT|EPIPE|PROTOCOL_CONNECTION_LOST|PROTOCOL_ENQUEUE_AFTER_FATAL_ERROR)/);
    if (match) return match[1];
  }
  return "";
}

function isConnectionRefusedError(error: unknown) {
  const code = getErrorCode(error);
  const message = error instanceof Error ? error.message : "";
  return code === "ECONNREFUSED" || /ECONNREFUSED/i.test(message);
}

function isTransientConnectionError(error: unknown) {
  const code = getErrorCode(error);
  const message = error instanceof Error ? error.message : "";
  return /^(ECONNREFUSED|ECONNRESET|ETIMEDOUT|EPIPE|PROTOCOL_CONNECTION_LOST|PROTOCOL_ENQUEUE_AFTER_FATAL_ERROR)$/.test(code)
    || /ECONNREFUSED|ECONNRESET|ETIMEDOUT|EPIPE|PROTOCOL_CONNECTION_LOST|Can't add new command when connection is in closed state/i.test(message);
}

async function withDatabaseRetry<T>(operation: () => Promise<T>): Promise<T> {
  try {
    return await operation();
  } catch (error) {
    if (!isTransientConnectionError(error)) {
      throw error;
    }

    resetPool();
    if (isConnectionRefusedError(error)) {
      await startLocalMysqlIfNeeded();
    }

    return await operation();
  }
}

export function getPool() {
  if (globalForMysql.financeMysqlPool) return globalForMysql.financeMysqlPool;

  const { host, port, user, password, database } = getDatabaseConfig();

  if (!password) {
    throw new Error("MYSQL_NOT_CONFIGURED:DB_PASSWORD. Add DB_PASSWORD to .env.local and match the MySQL instance configured in database/FinanceAI-my.ini.");
  }

  globalForMysql.financeMysqlPool = mysql.createPool({
    host,
    port,
    user,
    password,
    database,
    waitForConnections: true,
    connectionLimit: 10,
    maxIdle: 10,
    idleTimeout: 60000,
    enableKeepAlive: true,
    keepAliveInitialDelay: 10000,
    connectTimeout: 10000,
    queueLimit: 0,
    dateStrings: true,
    charset: "utf8mb4",
  });

  if (process.env.NODE_ENV !== "production") {
    console.info(`[DB] Pool initialized (${host}:${port}/${database})`);
  }

  return globalForMysql.financeMysqlPool;
}

export async function getConnection(): Promise<PoolConnection> {
  return withDatabaseRetry(async () => {
    const conn = await getPool().getConnection();
    try {
      await conn.ping();
      return conn;
    } catch (error) {
      conn.destroy();
      throw error;
    }
  });
}

export async function query<T extends RowDataPacket[] | ResultSetHeader[]>(sql: string, values: unknown[] = []) {
  const rows = await withDatabaseRetry(async () => {
    const pool = getPool();
    const [result] = await pool.execute<T>(sql, values as SqlValue[]);
    return result;
  });

  if (process.env.NODE_ENV !== "production") {
    const trimmedSql = sql.trim();
    if (/^INSERT\s+/i.test(trimmedSql) || /^UPDATE\s+/i.test(trimmedSql) || /^DELETE\s+/i.test(trimmedSql)) {
      const safeRows = rows as ResultSetHeader[] | RowDataPacket[];
      const result = Array.isArray(safeRows) && safeRows[0] && "affectedRows" in safeRows[0] ? safeRows[0] as ResultSetHeader : null;
      console.info("[DB] write operation", {
        operation: trimmedSql.split(" ", 1)[0].toUpperCase(),
        affectedRows: result?.affectedRows ?? null,
        insertId: result?.insertId ?? null,
      });
    }
  }

  return rows;
}

export async function pingDatabase() {
  const diagnostics = getDatabaseDiagnostics();
  const rows = await withDatabaseRetry(async () => {
    const [result] = await getPool().execute<RowDataPacket[]>(
      "SELECT DATABASE() AS database_name, @@hostname AS server_host, @@port AS mysql_port"
    );
    return result;
  });
  const row = rows[0] ?? {};

  return {
    ...diagnostics,
    connectedDatabase: String(row.database_name ?? diagnostics.database),
    serverHost: String(row.server_host ?? diagnostics.host),
    serverPort: Number(row.mysql_port ?? diagnostics.port),
  };
}
