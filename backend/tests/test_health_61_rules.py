"""US-01M4APE2: health findings that read the project directory."""

import datetime
import os
from pathlib import Path

from sdlc_lens.services.health_check import run_health_check


def _touch(path: Path, day: datetime.date, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    stamp = datetime.datetime(day.year, day.month, day.day, 12, 0, tzinfo=datetime.UTC)
    os.utime(path, (stamp.timestamp(), stamp.timestamp()))


def test_missing_latest_stale_index_and_unsigned_report(tmp_path: Path) -> None:
    story = tmp_path / "stories" / "US0001.md"
    _touch(story, datetime.date(2026, 10, 7), "# US0001\n")
    index = tmp_path / "stories" / "_index.md"
    _touch(
        index,
        datetime.date(2026, 1, 1),
        "**Last Updated:** 2026-01-01\n\n| [US0001](US0001.md) | A story |\n",
    )
    report = tmp_path / "reports" / "RPT0001.md"
    _touch(report, datetime.date(2026, 10, 1), "# RPT0001\n\nNo sign-off here.\n")

    result = run_health_check([], project_slug="p", source_path=str(tmp_path))
    by_rule = {finding.rule_id: finding for finding in result.findings}
    assert by_rule["MISSING_LATEST"].severity == "medium"
    assert by_rule["STALE_INDEX_STAMP"].severity == "low"
    assert by_rule["UNSIGNED_REPORT"].severity == "medium"
