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


def _cell(item: object) -> object:
    """The value a report figure records. A bare cell is already the value."""
    if isinstance(item, dict):
        return item.get("value")
    return item


def _named_section(payload: dict, key: str) -> dict:
    for section in payload.get("sections") or []:
        if isinstance(section, dict) and section.get("key") == key:
            return section
    return {}


def is_signed(payload: dict) -> bool:
    """A report Maya can treat as the report of record for its run."""
    signature = payload.get("signature") if isinstance(payload.get("signature"), dict) else {}
    principal = str((signature or {}).get("principal") or "")
    fingerprint = str((signature or {}).get("fingerprint") or "")
    if not principal or principal == "unsigned":
        return False
    return bool(fingerprint) and fingerprint != "not yet signed"


def cost_view(payload: dict) -> dict:
    """Cost figures copied from the report. Ratios and rates are not recomputed."""
    estimates = _named_section(payload, "estimates")
    cost = _named_section(payload, "cost")
    calibration = _named_section(payload, "calibration")
    rows = []
    for row in estimates.get("rows") or []:
        if not isinstance(row, dict):
            continue
        rows.append(
            {
                "measure": _cell(row.get("est_measure")),
                "forecast": _cell(row.get("est_forecast")),
                "actual": _cell(row.get("est_actual")),
                "ratio": _cell(row.get("est_ratio")),
            }
        )
    models = []
    for row in cost.get("rows") or []:
        if isinstance(row, dict):
            models.append(
                {
                    "model": _cell(row.get("model_name")),
                    "tokens": _cell(row.get("model_tokens")),
                }
            )
    figures = cost.get("figures") or {}
    cal = calibration.get("figures") or {}
    delivered = (_named_section(payload, "delivered").get("figures") or {})
    return {
        "report_id": payload.get("report_id"),
        "run_id": payload.get("run_id"),
        "generated_at": payload.get("generated_at"),
        "estimates": rows,
        "tokens_by_model": models,
        "tokens_total": _cell(figures.get("tokens_total")),
        "tokens_delegated": _cell(figures.get("tokens_delegated")),
        "calibration": {
            "tokens_per_point": _cell(cal.get("cal_tokens_per_point")),
            "minutes_per_point": _cell(cal.get("cal_minutes_per_point")),
        },
        # Velocity is the points the report recorded as delivered, not the
        # calibration rate derived from them.
        "velocity": {"points": _cell(delivered.get("points_delivered"))},
    }


def cost_trend(payloads: list[dict]) -> list[dict]:
    """One signed report per run, earliest first. Unsigned reports are omitted."""
    groups: dict[str, list[dict]] = {}
    for payload in payloads:
        if not is_signed(payload):
            continue
        key = str(payload.get("run_id") or payload.get("report_id") or "")
        groups.setdefault(key, []).append(payload)
    chosen: list[dict] = []
    for items in groups.values():
        items.sort(key=lambda row: str(row.get("generated_at") or ""))
        chosen.append(items[-1])
    chosen.sort(key=lambda row: str(row.get("generated_at") or ""))
    return [cost_view(payload) for payload in chosen]


def pricing_snapshot(payload: dict) -> dict | None:
    """The report's own prices, when it carries them. Absent means use the table."""
    snap = payload.get("pricing_snapshot")
    if not isinstance(snap, dict):
        return None
    models = snap.get("models")
    if not isinstance(models, dict) and not snap.get("as_of"):
        return None
    return {"as_of": snap.get("as_of"), "models": dict(models or {})}


def price_tokens(models: list[dict], prices: dict, as_of: object, source: str) -> dict:
    """Money from the report's token counts and one price source. Missing prices are not zero."""
    lines = []
    for row in models:
        name = row.get("model")
        tokens = row.get("tokens")
        price = prices.get(name) if isinstance(name, str) else None
        if price is None:
            lines.append({"model": name, "tokens": tokens, "unpriced": True, "amount": None})
            continue
        amount = None if tokens is None else float(tokens) * float(price)
        lines.append({"model": name, "tokens": tokens, "unpriced": False, "amount": amount})
    return {"label": "estimate", "source": source, "as_of": as_of, "lines": lines}


_NOT_MEASURED = {"not measured", "not_measured", "unmeasured"}


def dora_view(payload: dict) -> dict:
    """DORA rows copied from the report. A not-measured value is never turned into zero."""
    section = _named_section(payload, "dora")
    figures = []
    for row in section.get("rows") or []:
        if not isinstance(row, dict):
            continue
        raw = _cell(row.get("dora_value"))
        text = str(raw).strip().lower() if raw is not None else ""
        not_measured = raw is None or text in _NOT_MEASURED
        figures.append(
            {
                "key": _cell(row.get("dora_key")),
                "value": None if not_measured else raw,
                "display": "not measured" if not_measured else raw,
                "not_measured": not_measured,
                "band": _cell(row.get("dora_band")),
                "mapping": _cell(row.get("dora_mapping")),
            }
        )
    return {
        "report_id": payload.get("report_id"),
        "run_id": payload.get("run_id"),
        "generated_at": payload.get("generated_at"),
        "figures": figures,
    }


def dora_portfolio(projects: list[dict]) -> dict:
    """Each project's figures keep their mapping. Differing mappings share no scale."""
    rendered = []
    mappings: set[str] = set()
    for project in projects:
        sprints = []
        for payload in project.get("payloads") or []:
            if not is_signed(payload):
                continue
            view = dora_view(payload)
            for figure in view["figures"]:
                mapping = figure.get("mapping")
                if mapping:
                    mappings.add(str(mapping))
            sprints.append(view)
        sprints.sort(key=lambda row: str(row.get("generated_at") or ""))
        rendered.append({"slug": project.get("slug"), "sprints": sprints})
    shared = len(mappings) == 1
    return {
        "projects": rendered,
        "comparative_scale": "shared" if shared else None,
    }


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
