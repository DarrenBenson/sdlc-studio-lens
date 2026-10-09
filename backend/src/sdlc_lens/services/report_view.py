"""Render a stored sprint report for a reader who will not open the file.

Schema 1 and schema 2 keep their sections. Any other schema is rendered
generically. A figure whose source is under ``.local/`` is labelled as private
run state. The fingerprint line never claims the report is authentic.
"""

from __future__ import annotations

import json

_PRIVATE = "private run state, not reviewable"
_KNOWN = {1, 2}


def _figure(item: object) -> dict | None:
    if not isinstance(item, dict):
        return None
    source = str(item.get("source") or "")
    rendered = {
        "key": item.get("key"),
        "value": item.get("value"),
        "source": source or None,
    }
    if ".local/" in source.replace("\\", "/"):
        rendered["label"] = _PRIVATE
    return rendered


def _section(section: dict, *, generic: bool) -> dict:
    figures = []
    for item in (section.get("figures") or {}).values():
        rendered = _figure(item)
        if rendered is not None:
            figures.append(rendered)
    rows = []
    for row in section.get("rows") or []:
        if isinstance(row, dict):
            cells = []
            for item in row.values():
                rendered = _figure(item)
                if rendered is not None:
                    cells.append(rendered)
            rows.append(cells)
        else:
            rows.append(row)
    return {
        "key": section.get("key"),
        "title": section.get("title") or section.get("key") or "Section",
        "generic": generic,
        "figures": figures,
        "rows": rows,
    }


def fingerprint_statement(payload: dict) -> str:
    """How the fingerprint is described. Never an authenticity claim."""
    signature = payload.get("signature") if isinstance(payload.get("signature"), dict) else {}
    signed = signature.get("fingerprint") if isinstance(signature, dict) else None
    content = payload.get("fingerprint")
    if not signed or signed == "not yet signed":
        return "unsigned"
    if content and signed == content:
        return "content matches the signed fingerprint"
    return "content does not match the signed fingerprint"


def render_report(payload: dict) -> dict:
    """The page model for one report object."""
    schema = payload.get("schema")
    known = schema in _KNOWN
    sections = [
        _section(section, generic=not known)
        for section in payload.get("sections") or []
        if isinstance(section, dict)
    ]
    goal = ""
    verdict = ""
    for section in payload.get("sections") or []:
        if not isinstance(section, dict):
            continue
        figures = section.get("figures") or {}
        if isinstance(figures, dict):
            sprint_goal = figures.get("sprint_goal")
            if isinstance(sprint_goal, dict) and sprint_goal.get("value"):
                goal = str(sprint_goal["value"])
            goal_verdict = figures.get("goal_verdict")
            if isinstance(goal_verdict, dict) and goal_verdict.get("value"):
                verdict = str(goal_verdict["value"])
    signoff = payload.get("signature") if isinstance(payload.get("signature"), dict) else {}
    principal = (signoff or {}).get("principal") or "unsigned"
    return {
        "schema": schema,
        "badge": None if known else "format not recognised",
        "report_id": payload.get("report_id"),
        "run_id": payload.get("run_id"),
        "retro_id": payload.get("retro_id"),
        "generated_at": payload.get("generated_at"),
        "goal": goal,
        "verdict": verdict,
        "signoff": {
            "principal": principal,
            "signed_at": (signoff or {}).get("signed_at"),
            "fingerprint": fingerprint_statement(payload),
        },
        "sections": sections,
    }


def render_stored(raw_text: str) -> dict:
    """Render stored JSON. A body that is not an object still renders generically."""
    try:
        payload = json.loads(raw_text)
    except json.JSONDecodeError:
        payload = {"schema": None, "sections": [{"key": "body", "title": "Body", "figures": {}}]}
    if not isinstance(payload, dict):
        payload = {"schema": None, "sections": []}
    return render_report(payload)


def latest_per_run(rendered: list[dict]) -> tuple[list[dict], list[dict]]:
    """Decision D2: the latest report for each run, and the earlier ones as history."""
    groups: dict[str, list[dict]] = {}
    for item in rendered:
        key = str(item.get("run_id") or item.get("report_id") or "")
        groups.setdefault(key, []).append(item)
    current: list[dict] = []
    history: list[dict] = []
    for items in groups.values():
        items.sort(key=lambda row: str(row.get("generated_at") or ""), reverse=True)
        current.append(items[0])
        history.extend(items[1:])
    current.sort(key=lambda row: str(row.get("generated_at") or ""), reverse=True)
    return current, history
