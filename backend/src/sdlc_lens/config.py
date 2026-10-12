"""Application configuration via environment variables."""

import json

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


settings = Settings()

# A table saved from the settings page overrides the environment until reset.
_price_override: dict | None = None


def price_table() -> dict:
    """The admin price table: ``as_of`` and ``models``. The override wins when set."""
    if _price_override is not None:
        return _price_override
    try:
        models = json.loads(settings.price_table_json or "{}")
    except json.JSONDecodeError:
        models = {}
    if not isinstance(models, dict):
        models = {}
    return {"as_of": settings.price_table_as_of, "models": models}


def set_price_table(as_of: str, models: dict) -> dict:
    """Replace the in-process admin price table."""
    global _price_override
    _price_override = {"as_of": as_of, "models": dict(models)}
    return _price_override


def reset_price_table() -> None:
    """Drop the in-process override so the environment table is read again."""
    global _price_override
    _price_override = None
