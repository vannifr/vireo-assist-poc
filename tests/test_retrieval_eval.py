"""Retrieval quality at CONFIDENCE_THRESHOLD on the labelled set tests/retrieval_eval.yaml (CR-015).

The limits are the values measured on 2026-12-17 with threshold 0.12 and act as a ratchet: a change
to the threshold, the vectoriser or the knowledge base that makes retrieval worse fails here.
The false-answer limit is a recorded baseline, not an accepted target (see docs/review/REVIEW_REPORT.yaml CR-015).
"""
from pathlib import Path

import yaml

from app.graph import CONFIDENCE_THRESHOLD, _classify_offline

MIN_TOP1_ACCURACY = 1.0      # in-scope queries whose first hit is the expected article
MAX_FALSE_HANDOVER = 0.0     # in-scope queries below the threshold
MAX_FALSE_ANSWER = 0.5       # out-of-scope queries at or above the threshold (offline, no model check)
QUERIES = yaml.safe_load((Path(__file__).parent / "retrieval_eval.yaml").read_text(encoding="utf-8"))["queries"]


def _first_hit(bot, query, threshold):
    c = _classify_offline(query)
    return bot.kb.search(c.search_query, k=1, intent=c.intent, min_score=threshold)[0]


def _rates(bot, threshold):
    in_scope = [r for r in QUERIES if r["expected"] != "none"]
    out_scope = [r for r in QUERIES if r["expected"] == "none"]
    hits = {r["q"]: _first_hit(bot, r["q"], threshold) for r in QUERIES}
    return {
        "top1": sum(hits[r["q"]].intent == r["expected"] for r in in_scope) / len(in_scope),
        "false_handover": sum(hits[r["q"]].score < threshold for r in in_scope) / len(in_scope),
        "false_answer": sum(hits[r["q"]].score >= threshold for r in out_scope) / len(out_scope),
    }


def test_set_covers_every_article(bot):
    intents = {p.intent for p in bot.kb.passages}
    for intent in intents:
        assert sum(r["expected"] == intent for r in QUERIES) >= 3
    assert sum(r["expected"] == "none" for r in QUERIES) >= len(intents)


def test_retrieval_quality_at_the_current_threshold(bot):
    rates = _rates(bot, CONFIDENCE_THRESHOLD)
    print(f"\nretrieval at threshold {CONFIDENCE_THRESHOLD}: {rates}")
    assert rates["top1"] >= MIN_TOP1_ACCURACY
    assert rates["false_handover"] <= MAX_FALSE_HANDOVER
    assert rates["false_answer"] <= MAX_FALSE_ANSWER


def test_threshold_trades_false_answers_for_false_handovers(bot):
    assert _rates(bot, 0.0)["false_answer"] > _rates(bot, CONFIDENCE_THRESHOLD)["false_answer"]
    assert _rates(bot, 0.3)["false_handover"] > _rates(bot, CONFIDENCE_THRESHOLD)["false_handover"]
