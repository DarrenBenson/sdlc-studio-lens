import path from "node:path";

// The admin the e2e run signs in as (BG-01M95C9Z). global-setup seeds a session for this
// login, and the backend webServer lists it in SDLC_LENS_ADMIN_LOGINS.
export const E2E_ADMIN_LOGIN = "e2e-admin";

// Browser storage state carrying the seeded session cookie; written by global-setup.
export const STORAGE_STATE = path.resolve(__dirname, ".auth/state.json");
