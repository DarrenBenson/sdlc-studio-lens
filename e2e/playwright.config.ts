import { defineConfig } from "@playwright/test";

import { E2E_ADMIN_LOGIN, STORAGE_STATE } from "./auth";

export default defineConfig({
  testDir: "./specs",
  fullyParallel: false,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 1 : 0,
  workers: 1,
  reporter: process.env.CI ? "github" : "list",
  use: {
    baseURL: "http://localhost:5173",
    // Every page runs signed in as the e2e admin (BG-01M95C9Z); global-setup writes it.
    storageState: STORAGE_STATE,
    trace: "on-first-retry",
    screenshot: "only-on-failure",
  },
  projects: [
    {
      name: "chromium",
      use: { browserName: "chromium" },
    },
  ],
  globalSetup: "./global-setup.ts",
  globalTeardown: "./global-teardown.ts",
  webServer: [
    {
      command:
        `cd ../backend && PYTHONPATH=src SDLC_LENS_DATABASE_URL=sqlite+aiosqlite:////tmp/sdlc-lens-e2e.db SDLC_LENS_ADMIN_LOGINS=${E2E_ADMIN_LOGIN} uvicorn sdlc_lens.main:create_app --factory --port 8000`,
      port: 8000,
      reuseExistingServer: !process.env.CI,
      timeout: 30_000,
    },
    {
      command: "cd ../frontend && npx vite --port 5173",
      port: 5173,
      reuseExistingServer: !process.env.CI,
      timeout: 30_000,
    },
  ],
});
