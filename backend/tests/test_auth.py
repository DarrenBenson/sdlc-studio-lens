"""Sign-in: anonymous calls are refused, a callback opens a session, admins mutate."""

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import async_sessionmaker

from sdlc_lens.api.deps import get_db
from sdlc_lens.config import settings
from sdlc_lens.main import create_app


class _Json:
    def __init__(self, body: dict, status_code: int = 200) -> None:
        self.status_code = status_code
        self._body = body

    def json(self) -> dict:
        return self._body


class _OAuth:
    def __init__(self, login: str) -> None:
        self.login = login

    async def __aenter__(self) -> "_OAuth":
        return self

    async def __aexit__(self, *_args) -> None:
        return None

    async def post(
        self, _url: str, data: dict | None = None, headers: dict | None = None
    ) -> _Json:
        del data, headers
        return _Json({"access_token": "ghu_user_token"})

    async def get(self, _url: str, headers: dict | None = None) -> _Json:
        del headers
        return _Json({"login": self.login})


@pytest.fixture
def raw_app(engine):
    application = create_app()
    session_factory = async_sessionmaker(engine, expire_on_commit=False)

    async def override_get_db():
        async with session_factory() as sess:
            yield sess

    application.dependency_overrides[get_db] = override_get_db
    application.state.session_factory = session_factory
    return application


@pytest.fixture
async def client(raw_app):
    transport = ASGITransport(app=raw_app)
    async with AsyncClient(transport=transport, base_url="http://test") as http:
        yield http


def _oauth(monkeypatch: pytest.MonkeyPatch, login: str) -> None:
    monkeypatch.setattr(settings, "github_oauth_client_id", "cid")
    monkeypatch.setattr(settings, "github_oauth_client_secret", "secret")
    monkeypatch.setattr(
        "sdlc_lens.services.github_oauth.httpx.AsyncClient",
        lambda *args, **kwargs: _OAuth(login),
    )


class TestAnonymous:
    async def test_api_without_a_session_is_refused(self, client: AsyncClient) -> None:
        refused = await client.get("/api/v1/projects")
        assert refused.status_code == 401
        assert refused.json()["error"]["code"] == "UNAUTHENTICATED"

        health = await client.get("/api/v1/system/health")
        assert health.status_code == 200

        login = await client.get("/api/v1/auth/login")
        assert login.status_code != 401


class TestLogin:
    async def test_callback_opens_a_session(
        self, client: AsyncClient, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        _oauth(monkeypatch, "ada")
        callback = await client.get("/api/v1/auth/callback?code=abc", follow_redirects=False)
        assert callback.status_code == 302

        projects = await client.get("/api/v1/projects")
        assert projects.status_code == 200


class TestAdmin:
    async def test_non_admin_mutation_is_refused_and_token_is_absent(
        self, raw_app, monkeypatch: pytest.MonkeyPatch, tmp_path
    ) -> None:
        monkeypatch.setattr(settings, "admin_logins", "ada")
        secret = "ghp_supersecretvalue"
        sdlc = tmp_path / "sdlc"
        sdlc.mkdir()

        ada = AsyncClient(transport=ASGITransport(app=raw_app), base_url="http://test")
        bob = AsyncClient(transport=ASGITransport(app=raw_app), base_url="http://test")
        async with ada, bob:
            _oauth(monkeypatch, "ada")
            await ada.get("/api/v1/auth/callback?code=ada", follow_redirects=False)
            created = await ada.post(
                "/api/v1/projects",
                json={"name": "Lens", "sdlc_path": str(sdlc), "access_token": secret},
            )
            assert created.status_code == 201
            assert secret not in created.text

            listed = await ada.get("/api/v1/projects")
            assert secret not in listed.text

            _oauth(monkeypatch, "bob")
            await bob.get("/api/v1/auth/callback?code=bob", follow_redirects=False)
            refused = await bob.post(
                "/api/v1/projects",
                json={"name": "Other", "sdlc_path": str(sdlc)},
            )
            assert refused.status_code == 403
            assert refused.json()["error"]["code"] == "FORBIDDEN"
