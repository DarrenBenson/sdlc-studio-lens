import { execSync } from "node:child_process";
import { randomBytes } from "node:crypto";
import fs from "node:fs";
import path from "node:path";

import { E2E_ADMIN_LOGIN, STORAGE_STATE } from "./auth";

const BACKEND_DIR = path.resolve(__dirname, "../backend");
const DB_PATH = "/tmp/sdlc-lens-e2e.db";
const DB_URL = `sqlite+aiosqlite:///${DB_PATH}`;
const API_BASE = "http://localhost:8000/api/v1";
const FIXTURES_DIR = path.resolve(__dirname, "fixtures/sdlc-docs");
const SESSION_COOKIE = "sdlc_lens_session";

// The API sits behind GitHub sign-in (BG-01M95C9Z). The e2e run cannot do the OAuth
// dance, so it seeds a server-side session for an admin login straight into the scratch
// database - exactly the row the /auth/callback route writes - and every request, from
// this setup and from the browser, carries that session's cookie. The backend webServer
// names the same login in SDLC_LENS_ADMIN_LOGINS (playwright.config.ts).
const SESSION_ID = randomBytes(32).toString("base64url");
const AUTH_HEADERS = { Cookie: `${SESSION_COOKIE}=${SESSION_ID}` };

function seedAdminSession(): void {
  const script = [
    "import sqlite3, sys",
    "db = sqlite3.connect(sys.argv[1])",
    "db.execute('INSERT INTO viewer_sessions (id, login, access_token, expires_at) "
      + "VALUES (?, ?, NULL, ?)', (sys.argv[2], sys.argv[3], '2099-01-01 00:00:00.000000'))",
    "db.commit()",
  ].join("\n");
  execSync(`python3 -c "${script}" ${DB_PATH} ${SESSION_ID} ${E2E_ADMIN_LOGIN}`, {
    stdio: "pipe",
  });
  fs.mkdirSync(path.dirname(STORAGE_STATE), { recursive: true });
  fs.writeFileSync(
    STORAGE_STATE,
    JSON.stringify({
      cookies: [
        {
          name: SESSION_COOKIE,
          value: SESSION_ID,
          domain: "localhost",
          path: "/",
          expires: -1,
          httpOnly: true,
          secure: false,
          sameSite: "Lax",
        },
      ],
      origins: [],
    }),
  );
}

async function waitForServer(
  url: string,
  timeoutMs: number = 30_000,
): Promise<void> {
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    try {
      const res = await fetch(url);
      if (res.ok) return;
    } catch {
      // Server not ready yet
    }
    await new Promise((r) => setTimeout(r, 500));
  }
  throw new Error(`Server at ${url} did not start within ${timeoutMs}ms`);
}

async function pollSyncComplete(
  slug: string,
  timeoutMs: number = 30_000,
): Promise<void> {
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    const res = await fetch(`${API_BASE}/projects/${slug}`, { headers: AUTH_HEADERS });
    if (res.ok) {
      const project = (await res.json()) as { sync_status: string };
      if (project.sync_status === "synced") return;
      if (project.sync_status === "error") {
        throw new Error("Sync failed with error status");
      }
    }
    await new Promise((r) => setTimeout(r, 500));
  }
  throw new Error(`Sync did not complete within ${timeoutMs}ms`);
}

export default async function globalSetup(): Promise<void> {
  // DO NOT unlink the database file here.
  //
  // Playwright starts the `webServer` processes BEFORE this runs, and the backend now
  // touches the database during startup (it clears any project left stuck in "syncing"
  // by a hard stop - BG-01KXDFGD). So by the time we get here the server has already
  // opened this SQLite file and is holding a pooled connection to it.
  //
  // Deleting the file out from under it leaves the server bound to a deleted inode: the
  // tables we then create with Alembic land in a NEW file the server never sees, and
  // every query fails with "no such table: projects". You cannot unlink a file a running
  // process is holding open and expect it to notice.
  //
  // Migrating in place is enough. `alembic upgrade head` is idempotent, and
  // global-teardown removes the file once the servers are down, so each run still starts
  // from a clean database.
  execSync("alembic upgrade head", {
    cwd: BACKEND_DIR,
    env: {
      ...process.env,
      PYTHONPATH: path.join(BACKEND_DIR, "src"),
      SDLC_LENS_DATABASE_URL: DB_URL,
    },
    stdio: "pipe",
  });
  seedAdminSession();

  // Wait for backend to be ready
  await waitForServer(`${API_BASE}/system/health`);

  // A crashed previous run can leave the fixture behind (the teardown removes the DB, but
  // only if it got to run). Clear it first so setup is idempotent rather than fragile.
  await fetch(`${API_BASE}/projects/e2e-test-project`, {
    method: "DELETE",
    headers: AUTH_HEADERS,
  }).catch(
    () => undefined,
  );

  // Create fixture project
  const createRes = await fetch(`${API_BASE}/projects`, {
    method: "POST",
    headers: { "Content-Type": "application/json", ...AUTH_HEADERS },
    body: JSON.stringify({
      name: "E2E Test Project",
      sdlc_path: FIXTURES_DIR,
    }),
  });

  if (!createRes.ok) {
    const body = await createRes.text();
    throw new Error(`Failed to create fixture project: ${createRes.status} ${body}`);
  }

  // Trigger sync
  const syncRes = await fetch(`${API_BASE}/projects/e2e-test-project/sync`, {
    method: "POST",
    headers: AUTH_HEADERS,
  });

  if (!syncRes.ok) {
    const body = await syncRes.text();
    throw new Error(`Failed to trigger sync: ${syncRes.status} ${body}`);
  }

  // Wait for sync to complete
  await pollSyncComplete("e2e-test-project");
}
