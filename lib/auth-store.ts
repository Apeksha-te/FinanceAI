import { query } from "@/lib/db/mysql";
import type { RowDataPacket } from "mysql2";

export type AuthUser = { id: string; name: string; email: string; password: string; emailVerified: boolean };
type AuthUserRow = RowDataPacket & { id: string; name: string; email: string; password_hash: string; email_verified: number | boolean };

let usersTableSchemaEnsured = false;

async function ensureUsersTableSchema() {
  if (usersTableSchemaEnsured) return;
  const rows = await query<RowDataPacket[]>("SELECT COLUMN_NAME FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = 'users'");
  const columns = new Set(rows.map((row) => row.COLUMN_NAME));

  const changes: string[] = [];
  if (!columns.has("name")) changes.push("ADD COLUMN name VARCHAR(191) NOT NULL DEFAULT ''");
  if (!columns.has("password_hash")) changes.push("ADD COLUMN password_hash VARCHAR(255) NOT NULL DEFAULT ''");
  if (!columns.has("email_verified")) changes.push("ADD COLUMN email_verified BOOLEAN NOT NULL DEFAULT TRUE");
  if (!columns.has("created_at")) changes.push("ADD COLUMN created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP");
  if (!columns.has("updated_at")) changes.push("ADD COLUMN updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP");

  if (changes.length > 0) {
    await query(`ALTER TABLE users ${changes.join(", ")}`);
  }

  const indexes = await query<RowDataPacket[]>("SHOW INDEX FROM users WHERE Key_name = 'users_email_unique'");
  if (indexes.length === 0) {
    await query("CREATE UNIQUE INDEX users_email_unique ON users (email)");
  }
  usersTableSchemaEnsured = true;
}

function mapUser(row: AuthUserRow): AuthUser { return { id: row.id, name: row.name, email: row.email, password: row.password_hash, emailVerified: Boolean(row.email_verified) }; }

export async function getAuthUser(email: string) {
  await ensureUsersTableSchema();
  const rows = await query<AuthUserRow[]>("SELECT id, name, email, password_hash, email_verified FROM users WHERE email = ? LIMIT 1", [email]);
  return rows[0] ? mapUser(rows[0]) : undefined;
}

export async function getAuthUserById(id: string) {
  await ensureUsersTableSchema();
  const rows = await query<AuthUserRow[]>("SELECT id, name, email, password_hash, email_verified FROM users WHERE id = ? LIMIT 1", [id]);
  return rows[0] ? mapUser(rows[0]) : undefined;
}

export async function saveAuthUser(user: Omit<AuthUser, "id" | "emailVerified"> & Partial<Pick<AuthUser, "id" | "emailVerified">>) {
  await ensureUsersTableSchema();
  const id = user.id ?? crypto.randomUUID();
  const emailVerified = user.emailVerified ?? true;
  await query("INSERT INTO users (id, name, email, password_hash, email_verified) VALUES (?, ?, ?, ?, ?) ON DUPLICATE KEY UPDATE name = VALUES(name), password_hash = VALUES(password_hash), email_verified = VALUES(email_verified), updated_at = CURRENT_TIMESTAMP", [id, user.name, user.email, user.password, emailVerified]);
  return { id, name: user.name, email: user.email, password: user.password, emailVerified };
}

export function publicAuthUser(user: AuthUser) { return { id: user.id, name: user.name, email: user.email, emailVerified: user.emailVerified }; }
