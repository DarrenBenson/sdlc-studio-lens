"""Installation sync needs no stored PAT. A legacy PAT still resolves."""

from unittest.mock import AsyncMock, patch

from sdlc_lens.db.models.project import Project
from sdlc_lens.services.sync_engine import collect_github_files, resolve_sync_token


def _project(**extra) -> Project:
    fields = {
        "slug": "lens",
        "name": "Lens",
        "source_type": "github",
        "repo_url": "https://github.com/owner/repo",
        "repo_branch": "main",
        "repo_path": "sdlc-studio",
        "config_blob_shas": None,
    }
    fields.update(extra)
    return Project(**fields)


class TestInstallationSync:
    async def test_sync_uses_installation_token_without_a_pat(self) -> None:
        project = _project(installation_id=42, access_token=None)
        fetch = AsyncMock(return_value=({}, {}, {}))
        mint = AsyncMock(return_value="ghs_installation")
        with (
            patch("sdlc_lens.services.github_source.fetch_github_files_and_config", fetch),
            patch("sdlc_lens.services.github_app.mint_installation_token", mint),
        ):
            await collect_github_files(project)
        mint.assert_awaited_once_with(42)
        assert fetch.await_args.kwargs["access_token"] == "ghs_installation"
        assert project.access_token is None


class TestLegacyPat:
    async def test_legacy_pat_still_resolves(self) -> None:
        project = _project(installation_id=None, access_token="ghp_legacy")
        assert await resolve_sync_token(project) == "ghp_legacy"
