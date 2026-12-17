"""Conversation log and the KPIs a chat team is judged on.

Every conversation is stored once (keyed by thread id) in data/conversations.json and updated
after each turn. Definitions (tests/test_metrics.py checks them):

- outcome of a conversation:
    handed_over  the bot handed over to an advisor at any point;
    contained    not handed over and the bot answered at least one question from the knowledge base;
    no_request   not handed over and no answer given (greeting only, off-topic only, abandoned).
- containment rate = contained / (contained + handed_over). no_request conversations are reported
  separately and are not in the denominator, so greetings and refusals do not inflate containment.
- handover rate = handed_over / (contained + handed_over), with the reasons behind it.
- main intent = first service intent of the conversation (greeting, off_topic and human_request are
  not service intents); turns after a handover ("waiting") add no intent.
- average customer turns per conversation, over all conversations.
- source = thread id prefix ("ui" for chats in the app, "sim" for scripted conversations); kpis(source=...)
  filters on it.

Storage: one JSON file, written atomically under a process-wide lock, which is safe for the threads
of one Streamlit process. Several processes writing at once need a real store (SQLite or the
contact-centre platform); that is a production step, not part of this POC.
"""
from __future__ import annotations

import json
import os
import tempfile
import threading
from collections import Counter
from datetime import datetime
from pathlib import Path

from langchain_core.messages import HumanMessage

LOG = Path(__file__).resolve().parent.parent / "data" / "conversations.json"
NON_SERVICE_INTENTS = {"greeting", "off_topic", "human_request"}
NO_INTENT = "no service intent"
_LOCK = threading.Lock()


def _read() -> dict:
    try:
        return json.loads(LOG.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def _write(log: dict) -> None:
    LOG.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=LOG.parent, prefix=LOG.name, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(log, f, indent=1)
    os.replace(tmp, LOG)  # atomic: readers see the old or the new file, never a partial one


def record(thread_id: str, state: dict) -> None:
    """Update the log entry of one conversation with the state after a turn."""
    route = state.get("route")
    with _LOCK:
        log = _read()
        conv = log.get(thread_id) or {"started": datetime.now().isoformat(timespec="seconds"), "intents": [],
                                      "answered": 0}
        intent = state.get("intent")
        if intent and intent not in NON_SERVICE_INTENTS and route != "waiting":
            conv["intents"].append(intent)
        conv["answered"] = conv.get("answered", 0) + (1 if route == "answered" else 0)
        conv["turns"] = sum(isinstance(m, HumanMessage) for m in state.get("messages", []))
        conv["handed_over"] = bool(state.get("handed_over"))
        conv["handover_reason"] = state.get("handover_reason") if conv["handed_over"] else None
        log[thread_id] = conv
        _write(log)


def outcome(conv: dict) -> str:
    if conv["handed_over"]:
        return "handed_over"
    return "contained" if conv.get("answered", 0) > 0 else "no_request"


def main_intent(conv: dict) -> str:
    return conv["intents"][0] if conv["intents"] else NO_INTENT


def kpis(source: str | None = None) -> dict:
    """KPIs over all conversations, or over those whose thread id starts with "<source>-"."""
    convs = [c for tid, c in _read().items() if source is None or tid.startswith(f"{source}-")]
    n = len(convs)
    if n == 0:
        return {"conversations": 0}
    outcomes = Counter(outcome(c) for c in convs)
    handed = [c for c in convs if c["handed_over"]]
    requests = outcomes["contained"] + outcomes["handed_over"]
    by_intent: dict[str, dict] = {}
    for c in convs:
        if outcome(c) == "no_request":
            continue
        row = by_intent.setdefault(main_intent(c), {"conversations": 0, "contained": 0})
        row["conversations"] += 1
        row["contained"] += 1 if outcome(c) == "contained" else 0
    for row in by_intent.values():
        row["containment"] = round(row["contained"] / row["conversations"], 2)
    return {
        "conversations": n,
        "no_request": outcomes["no_request"],
        "containment_rate": round(outcomes["contained"] / requests, 2) if requests else 0.0,
        "handover_rate": round(outcomes["handed_over"] / requests, 2) if requests else 0.0,
        "avg_turns": round(sum(c["turns"] for c in convs) / n, 1),
        "handover_reasons": dict(Counter(c["handover_reason"] for c in handed).most_common()),
        "by_intent": dict(sorted(by_intent.items(), key=lambda kv: -kv[1]["conversations"])),
    }


def reset() -> None:
    with _LOCK:
        LOG.unlink(missing_ok=True)
