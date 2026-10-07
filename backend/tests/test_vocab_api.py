"""US-01M4APFQ: one vocabulary, and the new terminal statuses count as done."""

import datetime

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from sdlc_lens.db.models.document import Document
from sdlc_lens.db.models.project import Project


@pytest.fixture
async def client(app):
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as c:
        yield c


def _doc(project_id: int, doc_type: str, doc_id: str, status: str) -> Document:
    return Document(
        project_id=project_id,
        doc_type=doc_type,
        doc_id=doc_id,
        title=doc_id,
        status=status,
        content=f"# {doc_id}",
        file_path=f"{doc_type}s/{doc_id}.md",
        file_hash="a" * 64,
        synced_at=datetime.datetime.now(tz=datetime.UTC),
    )


@pytest.mark.asyncio
async def test_vocab_endpoint(client: AsyncClient) -> None:
    response = await client.get("/api/v1/vocab")
    assert response.status_code == 200
    body = response.json()
    assert "Superseded" in body["statuses"]["epic"]
    assert "issue" in body["statuses"]
    assert "charter" in body["statuses"]
    assert body["prefixes"]["IS"] == "issue"
    assert body["prefixes"]["SC"] == "charter"
    assert body["prefixes"]["RPT"] == "report"
    assert body["prefixes"]["HO"] == "handoff"
    assert body["prefixes"]["D"] == "decision"
    assert "Superseded" in body["terminal"]["epic"]
    assert "Won't Implement" in body["terminal"]["story"]
    assert "Spent" in body["terminal"]["charter"]


@pytest.mark.asyncio
async def test_terminal_counts_as_done(client: AsyncClient, session: AsyncSession) -> None:
    project = Project(slug="vocab-proj", name="Vocab", sdlc_path="/tmp/vocab")
    session.add(project)
    await session.commit()
    await session.refresh(project)
    session.add_all(
        [
            _doc(project.id, "story", "US1", "Won't Implement"),
            _doc(project.id, "epic", "EP1", "Superseded"),
            _doc(project.id, "charter", "SC1", "Spent"),
            _doc(project.id, "story", "US2", "In Progress"),
        ]
    )
    await session.commit()

    response = await client.get("/api/v1/projects/vocab-proj/stats")
    assert response.status_code == 200
    # Three terminal artefacts out of four counted types.
    assert response.json()["completion_percentage"] == 75.0
