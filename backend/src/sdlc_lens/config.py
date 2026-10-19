"""Application configuration via environment variables."""

import json
from pathlib import Path

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    model_config = {"env_prefix": "SDLC_LENS_"}

    host: str = "0.0.0.0"
    port: int = 8000
    database_url: str = "sqlite+aiosqlite:///data/db/sdlc_lens.db"
    log_level: str = "INFO"
    # Optional allowlist base for local project sdlc_path values. When set, any
    # local sdlc_path must resolve to a location within this directory. When
    # None (default), no restriction is applied (backward compatible).
    allowed_project_base: str | None = None
    # Optional urlsafe base64 Fernet key for encrypting stored access tokens at
    # rest (env SDLC_LENS_TOKEN_ENCRYPTION_KEY). When set, GitHub PATs are
    # encrypted in the database and transparently decrypted for API calls. When
    # None (default), tokens are stored as plaintext (opt-in, backward compatible).
    token_encryption_key: str | None = None
    # Seconds between background freshness polls of auto-sync projects. Set to 0 to
    # DISABLE the poller entirely - no task is created at all, rather than one that idles
    # (env SDLC_LENS_SYNC_POLL_INTERVAL_SECONDS).
    sync_poll_interval_seconds: int = 300
    # Ceiling on the exponential backoff applied to a project that keeps failing its poll,
    # so an expired token cannot have us hammering GitHub every tick for ever.
    sync_poll_max_backoff_seconds: int = 3600
    # Admin price table for token money. JSON object of model name to price per
    # token. Empty until an admin sets it. Env: SDLC_LENS_PRICE_TABLE_JSON and
    # SDLC_LENS_PRICE_TABLE_AS_OF.
    price_table_as_of: str = ""
    price_table_json: str = "{}"
    # Where a saved table is stored so every worker reads the same file after a
    # restart. Empty uses a file beside the sqlite database. Env:
    # SDLC_LENS_PRICE_TABLE_PATH.
    price_table_path: str = ""
    # Session cookie signing is separate from token encryption. A deployment
    # that leaves the default secret is still able to sign in, and should set
    # SDLC_LENS_SESSION_SECRET before it is reachable beyond one operator.
    session_secret: str = "lens-dev-session"
    # Comma-separated GitHub logins. D4: org team membership does not grant admin.
    admin_logins: str = ""
    # Comma-separated login:slug pairs. A local project is visible to a
    # non-admin only when their login is granted that slug.
    local_grants: str = ""
    github_oauth_client_id: str = ""
    github_oauth_client_secret: str = ""
    github_app_id: str = ""
    # PEM, with newlines escaped as \n when set from the environment.
    github_app_private_key: str = ""
    public_base_url: str = "http://localhost:8000"


settings = Settings()


def stored_price_table_path() -> Path:
    """The file every worker reads. A set path wins; otherwise beside the database."""
    if settings.price_table_path.strip():
        return Path(settings.price_table_path)
    url = settings.database_url
    marker = ":///"
    if "sqlite" in url and marker in url:
        raw = url.split(marker, 1)[1].split("?", 1)[0]
        if raw and not raw.startswith(":memory:"):
            return Path(raw).parent / "price-table.json"
    return Path("data/db/price-table.json")


def _env_table() -> dict:
    try:
        models = json.loads(settings.price_table_json or "{}")
    except json.JSONDecodeError:
        models = {}
    if not isinstance(models, dict):
        models = {}
    return {"as_of": settings.price_table_as_of, "models": models}


def price_table() -> dict:
    """The admin price table. A file on disk wins over the environment, and is re-read."""
    path = stored_price_table_path()
    if path.is_file():
        try:
            stored = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            stored = None
        if isinstance(stored, dict) and isinstance(stored.get("models"), dict):
            return {"as_of": str(stored.get("as_of") or ""), "models": stored["models"]}
    return _env_table()


def set_price_table(as_of: str, models: dict) -> dict:
    """Write the admin price table where every worker will read it."""
    table = {"as_of": as_of, "models": dict(models)}
    path = stored_price_table_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(table), encoding="utf-8")
    return table


def reset_price_table() -> None:
    """Remove the stored table so the environment table is read again."""
    path = stored_price_table_path()
    if path.is_file():
        path.unlink()
