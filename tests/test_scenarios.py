"""scenarios.yaml is the one source of the demo story (CR-026, CR-029): every scenario is played
offline and with a stub model, and the documents that refer to it are checked against it."""
import re
from pathlib import Path

import pytest
import simulate
from conftest import StubLLM

from app import metrics
from app.graph import Assistant

ROOT = Path(__file__).resolve().parent.parent
SCENARIOS = simulate.load_scenarios()


def _check(scenario, state):
    expect = scenario["expect"]
    assert state["route"] == expect["route"]
    if expect["route"] == "handover":
        assert state["handed_over"]
        assert state["handover_reason"].startswith(expect["reason"])
        assert state["agent_summary"]
    else:
        assert not state.get("handed_over")
    if "article" in expect:
        assert state["passages"][0]["article"] == expect["article"]
        assert state["confidence"] > 0


@pytest.mark.parametrize("scenario", SCENARIOS, ids=lambda s: s["id"])
def test_scenario_offline(bot, scenario):
    tid, state = simulate.play(bot, scenario["turns"])
    assert tid.startswith("sim-")
    _check(scenario, state)
    if "article" in scenario["expect"]:  # offline answer is the passage itself, with its source
        assert state["messages"][-1].content.endswith(f"(From: {scenario['expect']['article']})")


@pytest.mark.parametrize("scenario", SCENARIOS, ids=lambda s: s["id"])
def test_scenario_with_stub_llm(scenario):
    """LLM code path with a model double that classifies like the offline rules."""
    _, state = simulate.play(Assistant(StubLLM(reply="stub reply")), scenario["turns"])
    _check(scenario, state)
    assert state["llm_fallback"] is None


def test_ids_are_unique_and_demo_steps_complete():
    assert len({s["id"] for s in SCENARIOS}) == len(SCENARIOS)
    assert sorted(s["demo_step"] for s in SCENARIOS if "demo_step" in s) == [1, 2, 3, 4, 5, 6]


def test_demo_script_quotes_the_scenario_turns():
    script = (ROOT / "DEMO_SCRIPT.md").read_text(encoding="utf-8")
    for s in (s for s in SCENARIOS if "demo_step" in s):
        step = re.search(rf"^{s['demo_step']}\. .*?(?=^\d+\. |\Z)", script, re.M | re.S).group(0)
        for turn in s["turns"]:
            assert turn in " ".join(step.split()), f"DEMO_SCRIPT step {s['demo_step']} does not quote {turn!r}"


def test_readme_states_the_scenario_count():
    assert f"run {len(SCENARIOS)} scripted conversations" in (ROOT / "README.md").read_text(encoding="utf-8")


def test_simulator_fills_the_kpi_log(bot, capsys, monkeypatch):
    monkeypatch.setattr("sys.argv", ["simulate.py", "--reset"])
    simulate.main()
    out = capsys.readouterr().out
    k = metrics.kpis("sim")
    assert out.startswith("Offline demo mode")
    assert ">> HANDOVER: Sensitive topic (cancel)" in out
    assert k["conversations"] == len(SCENARIOS)
    assert k["no_request"] == 2
    handed = sum(s["expect"]["route"] == "handover" for s in SCENARIOS)
    answered = sum(s["expect"]["route"] == "answered" for s in SCENARIOS)
    assert k["containment_rate"] == round(answered / (answered + handed), 2)
