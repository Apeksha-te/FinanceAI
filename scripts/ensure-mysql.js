const fs = require("fs");
const net = require("net");
const path = require("path");
const { spawn } = require("child_process");

const HOST = process.env.DB_HOST?.trim() || "127.0.0.1";
const PORT = Number(process.env.DB_PORT?.trim() || "3307");
const MYSQLD_PATH = process.env.MYSQLD_PATH?.trim() || "C:/Program Files/MySQL/MySQL Server 8.4/bin/mysqld.exe";
const INI_PATH = path.resolve(__dirname, "..", "database", "FinanceAI-my.ini");

function isPortOpen(host, port, timeoutMs = 600) {
  return new Promise((resolve) => {
    const socket = net.connect({ host, port });
    const done = (open) => {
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

async function ensureMysqlRunning() {
  if (await isPortOpen(HOST, PORT)) {
    return true;
  }

  if (!["127.0.0.1", "localhost"].includes(HOST.toLowerCase())) {
    console.warn(`[DB] ${HOST}:${PORT} is unreachable and is not a local MySQL instance.`);
    return false;
  }

  if (!fs.existsSync(MYSQLD_PATH) || !fs.existsSync(INI_PATH)) {
    console.warn(`[DB] Local MySQL binary or config missing: ${MYSQLD_PATH} / ${INI_PATH}`);
    return false;
  }

  console.info(`[DB] Starting local MySQL on ${HOST}:${PORT}...`);
  const child = spawn(MYSQLD_PATH, [`--defaults-file=${INI_PATH}`], {
    detached: true,
    stdio: "ignore",
    windowsHide: true,
  });
  child.unref();

  const deadline = Date.now() + 15000;
  while (Date.now() < deadline) {
    if (await isPortOpen(HOST, PORT, 400)) {
      console.info(`[DB] Local MySQL is ready on ${HOST}:${PORT}.`);
      return true;
    }
    await new Promise((r) => setTimeout(r, 200));
  }

  console.error(`[DB] Timed out waiting for MySQL on ${HOST}:${PORT}.`);
  return false;
}

ensureMysqlRunning()
  .then((ready) => process.exit(ready ? 0 : 1))
  .catch((err) => {
    console.error("[DB] Failed to ensure MySQL:", err);
    process.exit(1);
  });

