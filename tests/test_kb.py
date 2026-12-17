"""Knowledge base: loader errors (CR-002), confidence of the shown passage (CR-003), passage size (CR-017)."""
import pytest
from conftest import StubLLM

from app import kb
from app.graph import CONFIDENCE_THRESHOLD, Assistant, Classification

GOOD = "---\ntitle: T\nintent: billing\n---\nFirst paragraph about invoices.\n\n---\n\nSecond paragraph after a rule.\n"


def _kb_dir(monkeypatch, tmp_path, **files):
    for name, text in files.items():
        (tmp_path / name).write_text(text, encoding="utf-8")
    monkeypatch.setattr(kb, "KB_DIR", tmp_path)


def test_body_may_contain_a_horizontal_rule(monkeypatch, tmp_path):
    _kb_dir(monkeypatch, tmp_path, **{"a.md": GOOD})
    passages = kb._load()
    assert [p.text for p in passages] == ["First paragraph about invoices.", "---", "Second paragraph after a rule."]
    assert {(p.article, p.intent) for p in passages} == {("T", "billing")}


@pytest.mark.parametrize("text, defect", [
    ("no front matter here\n", "missing front matter"),
    ("---\ntitle T\nintent: billing\n---\nbody\n", "front matter"),
    ("---\ntitle: T\n---\nbody\n", "'title' and 'intent'"),
    ("---\ntitle: [unclosed\nintent: x\n---\nbody\n", "not valid YAML"),
])
def test_malformed_article_names_file_and_defect(monkeypatch, tmp_path, text, defect):
    _kb_dir(monkeypatch, tmp_path, **{"broken.md": text})
    with pytest.raises(ValueError, match="broken.md") as err:
        kb._load()
    assert defect in str(err.value)


def test_empty_kb_directory_fails_loudly(monkeypatch, tmp_path):
    _kb_dir(monkeypatch, tmp_path)
    with pytest.raises(ValueError, match="no help articles"):
        kb.KnowledgeBase()


# ---------------------------------------------------------------- CR-003
QUERY, WRONG_INTENT = "about data", "billing"  # best raw passage is plan_change; the billing one is below threshold


def test_boost_never_promotes_a_passage_below_the_threshold(bot):
    raw_best = bot.kb.search(QUERY, k=1)[0]
    boosted_everywhere = bot.kb.search(QUERY, k=1, intent=WRONG_INTENT)[0]
    assert raw_best.intent == "plan_change"
    assert raw_best.score >= CONFIDENCE_THRESHOLD
    assert boosted_everywhere.intent == WRONG_INTENT
    assert boosted_everywhere.score < CONFIDENCE_THRESHOLD  # the defect
    first = bot.kb.search(QUERY, k=1, intent=WRONG_INTENT, min_score=CONFIDENCE_THRESHOLD)[0]
    assert (first.intent, first.score) == (raw_best.intent, raw_best.score)


def test_confidence_is_the_score_of_the_passage_answered_from(thread):
    c = Classification(intent=WRONG_INTENT, sentiment="neutral", wants_human=False, sensitive=False,
                       search_query=QUERY)
    s = Assistant(StubLLM(reply="ok", classification=c)).chat(thread, "x")
    assert s["route"] == "answered"  # before the fix: a false low-confidence handover
    assert s["confidence"] == s["passages"][0]["score"] >= CONFIDENCE_THRESHOLD
    assert s["passages"][0]["article"] == "Changing your plan or adding mobile data"


def test_boost_still_prefers_the_classified_intent_among_qualifying_passages(bot):
    hits = bot.kb.search("refurbished iphone discount", k=2, intent="billing", min_score=CONFIDENCE_THRESHOLD)
    assert hits[0].intent == "billing"
    assert hits[0].score >= CONFIDENCE_THRESHOLD
    assert hits[0].score < hits[1].score  # reported score stays raw


# ---------------------------------------------------------------- CR-017
def test_passages_are_long_enough_to_answer(bot):
    assert min(len(p.text.split()) for p in bot.kb.passages) >= 15
    assert len(bot.kb.articles) == 6
