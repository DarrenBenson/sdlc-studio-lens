"""Sprint report rendering: schema 1, schema 2, an unknown schema, and the fingerprint line."""

import json
from pathlib import Path

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from sdlc_lens.db.models.project import Project
from sdlc_lens.services.report_view import fingerprint_statement, render_report
from sdlc_lens.services.sync_engine import sync_project

FIXTURES = Path(__file__).parent / "fixtures" / "reports"


def _page(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


class TestRender:
    def test_schema_1_and_2_fixtures_render(self) -> None:
        for name in ("RPT0002.json", "RPT0010.json", "RPT0019.json"):
            page = render_report(_page(name))
            assert page["badge"] is None
            assert page["sections"]
            assert "authentic" not in json.dumps(page).lower()

    def test_unknown_schema_is_generic(self) -> None:
        page = render_report(
            {
                "schema": 9,
                "report_id": "RPT0099",
                "sections": [{"key": "notes", "title": "Notes", "figures": {}, "rows": []}],
            }
        )
        assert page["badge"] == "format not recognised"
        assert page["sections"][0]["generic"] is True

    def test_fingerprint_is_a_content_match_not_an_authenticity_claim(self) -> None:
        match = fingerprint_statement({"fingerprint": "abc", "signature": {"fingerprint": "abc"}})
        assert match == "content matches the signed fingerprint"
        miss = fingerprint_statement({"fingerprint": "abc", "signature": {"fingerprint": "no"}})
        assert "authentic" not in miss

    def test_local_source_is_labelled_private(self) -> None:
        page = render_report(
            {
                "schema": 2,
                "report_id": "RPT0001",
                "fingerprint": "abc",
                "signature": {"fingerprint": "abc", "principal": "Ada"},
                "sections": [
                    {
                        "key": "goal",
                        "title": "Goal",
                        "figures": {
                            "sprint_goal": {
                                "key": "sprint_goal",
                                "value": "Ship it",
                                "source": "sdlc-studio/.local/run-state.json",
                            }
                        },
                    }
                ],
            }
        )
        figure = page["sections"][0]["figures"][0]
        assert figure["label"] == "private run state, not reviewable"


@pytest.fixture
async def client(app):
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as c:
        yield c


@pytest.mark.asyncio
async def test_timeline_keeps_earlier_reports_as_history(
    client: AsyncClient, session: AsyncSession, tmp_path: Path
) -> None:
    root = tmp_path / "sdlc-studio" / "reports"
    root.mkdir(parents=True)
    older = {
        "schema": 2,
        "report_id": "RPT0001",
        "run_id": "RUN-1",
        "generated_at": "2026-10-01T00:00:00Z",
        "fingerprint": "a",
        "signature": {"fingerprint": "a", "principal": "Ada"},
        "sections": [],
    }
    newer = {**older, "report_id": "RPT0002", "generated_at": "2026-10-02T00:00:00Z"}
    (root / "RPT0001.json").write_text(json.dumps(older), encoding="utf-8")
    (root / "RPT0002.json").write_text(json.dumps(newer), encoding="utf-8")
    project = Project(
        slug="p",
        name="P",
        source_type="local",
        sdlc_path=str(tmp_path / "sdlc-studio"),
    )
    session.add(project)
    await session.commit()
    await session.refresh(project)
    await sync_project(project, session)
    listed = await client.get("/api/v1/projects/p/reports")
    assert listed.status_code == 200
    body = listed.json()
    assert [row["report_id"] for row in body["reports"]] == ["RPT0002"]
    assert [row["report_id"] for row in body["history"]] == ["RPT0001"]
    page = await client.get("/api/v1/projects/p/reports/RPT0002")
    assert page.status_code == 200
    assert page.json()["signoff"]["fingerprint"] == "content matches the signed fingerprint"


def _cost_report(report_id: str, run_id: str, generated_at: str, *, signed: bool = True) -> dict:
    body = {
        "schema": 2,
        "report_id": report_id,
        "run_id": run_id,
        "generated_at": generated_at,
        "fingerprint": "abc",
        "sections": [
            {
                "key": "estimates",
                "rows": [
                    {
                        "est_measure": {"value": "Points"},
                        "est_forecast": {"value": 5},
                        "est_actual": {"value": 5},
                        "est_ratio": {"value": "kept-as-written"},
                    },
                    {
                        "est_measure": {"value": "Tokens"},
                        "est_forecast": {"value": 100},
                        "est_actual": {"value": 80},
                        "est_ratio": {"value": "0.8x"},
                    },
                ],
            },
            {
                "key": "cost",
                "figures": {"tokens_total": {"value": 100}},
                "rows": [
                    {"model_name": {"value": "opus"}, "model_tokens": {"value": 80}},
                    {"model_name": {"value": "haiku"}, "model_tokens": {"value": 20}},
                ],
            },
            {
                "key": "delivered",
                "figures": {"points_delivered": {"value": 21}},
            },
            {
                "key": "calibration",
                "figures": {
                    "cal_tokens_per_point": {"value": 20},
                    "cal_minutes_per_point": {"value": 1.5},
                },
            },
        ],
    }
    if signed:
        body["signature"] = {
            "fingerprint": "abc",
            "principal": "Ada",
            "signed_at": generated_at,
        }
    return body


async def _sync_reports(
    session: AsyncSession, tmp_path: Path, slug: str, reports: dict[str, dict]
) -> None:
    root = tmp_path / slug / "sdlc-studio" / "reports"
    root.mkdir(parents=True)
    for name, payload in reports.items():
        (root / name).write_text(json.dumps(payload), encoding="utf-8")
    project = Project(
        slug=slug,
        name=slug,
        source_type="local",
        sdlc_path=str(tmp_path / slug / "sdlc-studio"),
    )
    session.add(project)
    await session.commit()
    await session.refresh(project)
    await sync_project(project, session)


@pytest.fixture(autouse=True)
def _isolate_price_table(tmp_path, monkeypatch):
    """Keep a saved price table out of the developer's data directory."""
    from sdlc_lens.config import reset_price_table, settings

    monkeypatch.setattr(settings, "price_table_path", str(tmp_path / "price-table.json"))
    reset_price_table()
    yield
    reset_price_table()


def test_price_table_is_read_from_the_file() -> None:
    from sdlc_lens.config import price_table, stored_price_table_path

    path = stored_price_table_path()
    path.write_text(
        json.dumps({"as_of": "2026-02-02", "models": {"opus": 4}}),
        encoding="utf-8",
    )
    assert price_table() == {"as_of": "2026-02-02", "models": {"opus": 4}}


class TestCost:
    @pytest.mark.asyncio
    async def test_figures_equal_the_report_of_record(
        self, client: AsyncClient, session: AsyncSession, tmp_path: Path
    ) -> None:
        source = _cost_report("RPT0001", "RUN-1", "2026-10-01T00:00:00Z")
        await _sync_reports(session, tmp_path, "cost", {"RPT0001.json": source})
        response = await client.get("/api/v1/projects/cost/cost")
        assert response.status_code == 200
        sprint = response.json()["sprints"][0]
        assert sprint["estimates"] == [
            {"measure": "Points", "forecast": 5, "actual": 5, "ratio": "kept-as-written"},
            {"measure": "Tokens", "forecast": 100, "actual": 80, "ratio": "0.8x"},
        ]
        assert sprint["tokens_by_model"] == [
            {"model": "opus", "tokens": 80},
            {"model": "haiku", "tokens": 20},
        ]
        assert sprint["tokens_total"] == 100
        assert sprint["calibration"] == {"tokens_per_point": 20, "minutes_per_point": 1.5}
        assert sprint["velocity"] == {"points": 21}
        assert sprint["velocity"] != sprint["calibration"]

    @pytest.mark.asyncio
    async def test_trend_covers_every_signed_sprint_in_order(
        self, client: AsyncClient, session: AsyncSession, tmp_path: Path
    ) -> None:
        await _sync_reports(
            session,
            tmp_path,
            "trend",
            {
                "RPT0003.json": _cost_report("RPT0003", "RUN-3", "2026-10-03T00:00:00Z"),
                "RPT0001.json": _cost_report("RPT0001", "RUN-1", "2026-10-01T00:00:00Z"),
                "RPT0009.json": _cost_report(
                    "RPT0009", "RUN-9", "2026-10-02T00:00:00Z", signed=False
                ),
            },
        )
        response = await client.get("/api/v1/projects/trend/cost")
        assert response.status_code == 200
        assert [row["report_id"] for row in response.json()["sprints"]] == ["RPT0001", "RPT0003"]

    @pytest.mark.asyncio
    async def test_money_uses_snapshot_when_present(
        self, client: AsyncClient, session: AsyncSession, tmp_path: Path
    ) -> None:
        from sdlc_lens.config import reset_price_table

        reset_price_table()
        source = _cost_report("RPT0001", "RUN-1", "2026-10-01T00:00:00Z")
        source["pricing_snapshot"] = {
            "as_of": "2026-09-01",
            "models": {"opus": 2, "haiku": 1},
        }
        await _sync_reports(session, tmp_path, "snap", {"RPT0001.json": source})
        saved = await client.put(
            "/api/v1/price-table",
            json={"as_of": "2026-01-01", "models": {"opus": 9, "haiku": 9}},
        )
        assert saved.status_code == 200
        sprint = (await client.get("/api/v1/projects/snap/cost")).json()["sprints"][0]
        assert sprint["money"]["source"] == "snapshot"
        assert sprint["money"]["as_of"] == "2026-09-01"
        amounts = {line["model"]: line["amount"] for line in sprint["money"]["lines"]}
        assert amounts == {"opus": 160.0, "haiku": 20.0}
        reset_price_table()

    @pytest.mark.asyncio
    async def test_money_uses_price_table_and_labels_estimate(
        self, client: AsyncClient, session: AsyncSession, tmp_path: Path
    ) -> None:
        from sdlc_lens.config import reset_price_table

        reset_price_table()
        source = _cost_report("RPT0001", "RUN-1", "2026-10-01T00:00:00Z")
        await _sync_reports(session, tmp_path, "table", {"RPT0001.json": source})
        await client.put(
            "/api/v1/price-table",
            json={"as_of": "2026-01-01", "models": {"opus": 3}},
        )
        money = (await client.get("/api/v1/projects/table/cost")).json()["sprints"][0]["money"]
        assert money["label"] == "estimate"
        assert money["source"] == "price_table"
        assert money["as_of"] == "2026-01-01"
        reset_price_table()

    @pytest.mark.asyncio
    async def test_unpriced_model_is_not_zero(
        self, client: AsyncClient, session: AsyncSession, tmp_path: Path
    ) -> None:
        from sdlc_lens.config import reset_price_table

        reset_price_table()
        source = _cost_report("RPT0001", "RUN-1", "2026-10-01T00:00:00Z")
        await _sync_reports(session, tmp_path, "unpriced", {"RPT0001.json": source})
        await client.put(
            "/api/v1/price-table",
            json={"as_of": "2026-01-01", "models": {"opus": 3}},
        )
        lines = {
            line["model"]: line
            for line in (await client.get("/api/v1/projects/unpriced/cost")).json()["sprints"][0][
                "money"
            ]["lines"]
        }
        assert lines["haiku"]["unpriced"] is True
        assert lines["haiku"]["amount"] is None
        assert lines["opus"]["amount"] == 240.0
        reset_price_table()


def _dora_report(report_id: str, run_id: str, mapping: str, value: object) -> dict:
    return {
        "schema": 2,
        "report_id": report_id,
        "run_id": run_id,
        "generated_at": "2026-10-01T00:00:00Z",
        "fingerprint": "abc",
        "signature": {"fingerprint": "abc", "principal": "Ada"},
        "sections": [
            {
                "key": "dora",
                "rows": [
                    {
                        "dora_key": {"value": "Deployment frequency"},
                        "dora_value": {"value": value},
                        "dora_mapping": {"value": mapping},
                        "dora_band": {"value": "on demand"},
                    }
                ],
            }
        ],
    }


class TestDora:
    @pytest.mark.asyncio
    async def test_figure_carries_band_and_mapping_and_not_measured_is_not_zero(
        self, client: AsyncClient, session: AsyncSession, tmp_path: Path
    ) -> None:
        measured = _dora_report("RPT0001", "RUN-1", "a push to main is a deploy", 4)
        missing = _dora_report("RPT0002", "RUN-2", "a push to main is a deploy", "not measured")
        await _sync_reports(
            session,
            tmp_path,
            "dora",
            {"RPT0001.json": measured, "RPT0002.json": missing},
        )
        body = (await client.get("/api/v1/projects/dora/dora")).json()
        figures = [sprint["figures"][0] for sprint in body["projects"][0]["sprints"]]
        by_value = {figure["display"]: figure for figure in figures}
        assert by_value[4]["band"] == "on demand"
        assert by_value[4]["mapping"] == "a push to main is a deploy"
        assert by_value["not measured"]["not_measured"] is True
        assert by_value["not measured"]["value"] is None
        assert by_value["not measured"]["value"] != 0
        assert by_value["not measured"]["band"] == "on demand"
        assert by_value["not measured"]["mapping"] == "a push to main is a deploy"

    @pytest.mark.asyncio
    async def test_different_mappings_are_not_on_one_scale(
        self, client: AsyncClient, session: AsyncSession, tmp_path: Path
    ) -> None:
        await _sync_reports(
            session,
            tmp_path,
            "left",
            {"RPT0001.json": _dora_report("RPT0001", "RUN-1", "push to main", 4)},
        )
        await _sync_reports(
            session,
            tmp_path,
            "right",
            {"RPT0002.json": _dora_report("RPT0002", "RUN-2", "a tagged release", 9)},
        )
        body = (await client.get("/api/v1/dora?slugs=left,right")).json()
        assert body["comparative_scale"] is None
        mappings = [
            figure["mapping"]
            for project in body["projects"]
            for sprint in project["sprints"]
            for figure in sprint["figures"]
        ]
        assert mappings == ["push to main", "a tagged release"]
        assert "scale" not in body
