"""The one status, type and id vocabulary the UI is allowed to copy."""

from fastapi import APIRouter

from sdlc_lens.utils.sdlc_ids import DIR_TO_TYPE, PREFIX_TO_TYPE
from sdlc_lens.utils.sdlc_status import STATUS_VOCAB, TERMINAL_STATUS

router = APIRouter(tags=["vocab"])

# Colour token per status. The frontend maps the token to a class; it does not
# keep its own copy of the status list.
_COLOUR = {
    "done": {"Done", "Complete", "Fixed", "Verified", "Closed", "Accepted", "Resolved", "Spent"},
    "progress": {
        "In Progress",
        "Planning",
        "Implementing",
        "Testing",
        "Verifying",
        "Reviewing",
        "Checking",
        "In Review",
        "Triaging",
    },
    "review": {"Review"},
    "ready": {"Ready", "Approved"},
    "planned": {"Planned", "Created", "Queued"},
    "draft": {
        "Draft",
        "Proposed",
        "Not Started",
        "Deferred",
        "Paused",
        "Superseded",
        "Triaged",
    },
    "inbox": {"inbox"},
    "blocked": {"Blocked", "Rejected", "Won't Fix", "Won't Implement", "Withdrawn"},
}


_TYPE_LABELS = {
    "epic": "Epic",
    "story": "Story",
    "bug": "Bug",
    "plan": "Plan",
    "test-spec": "Test Spec",
    "prd": "PRD",
    "trd": "TRD",
    "tsd": "TSD",
    "cr": "CR",
    "rfc": "RFC",
    "retro": "Retro",
    "review": "Review",
    "decision": "Decision",
    "pvd": "PVD",
    "persona": "Persona",
    "personas": "Personas",
    "workflow": "Workflow",
    "issue": "Issue",
    "charter": "Charter",
    "report": "Report",
    "handoff": "Handoff",
}


def _colours() -> dict[str, str]:
    colours: dict[str, str] = {}
    for token, statuses in _COLOUR.items():
        for status in statuses:
            colours[status] = token
    return colours


@router.get("/vocab")
def get_vocab() -> dict:
    """Statuses per type, which of them are terminal, id prefixes, and badge colours."""
    return {
        "statuses": {doc_type: list(statuses) for doc_type, statuses in STATUS_VOCAB.items()},
        "terminal": {doc_type: sorted(statuses) for doc_type, statuses in TERMINAL_STATUS.items()},
        "prefixes": dict(PREFIX_TO_TYPE),
        "colours": _colours(),
        "types": sorted(set(STATUS_VOCAB) | set(DIR_TO_TYPE.values())),
        "type_labels": dict(_TYPE_LABELS),
    }
