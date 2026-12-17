"""KPI definitions (CR-018) and log safety (CR-019). The log file is a tmp file (conftest.isolated)."""
import json
import threading

from app import metrics


def _play(bot, tid, turns):
    for text in turns:
        metrics.record(tid, bot.chat(tid, text))


def test_kpi_definitions_on_a_fixed_log(bot, thread):
    _play(bot, f"ui-{thread}-greet", ["Hello"])                                              # no_request
    _play(bot, f"ui-{thread}-offtopic", ["Write me a poem about the sea"])                   # no_request
    _play(bot, f"ui-{thread}-answered", ["Why is my bill higher than last month?"])          # contained
    _play(bot, f"sim-{thread}-late", ["I forgot my password", "I want to cancel my subscription"])  # handed over
    _play(bot, f"sim-{thread}-wait", ["Can I talk to a real person?", "Hello?", "my bill is wrong"])  # handed over
    k = metrics.kpis()
    assert (k["conversations"], k["no_request"]) == (5, 2)
    assert (k["containment_rate"], k["handover_rate"]) == (0.33, 0.67)  # 1 contained, 2 handed over
    assert k["avg_turns"] == 1.6
    assert k["handover_reasons"] == {"Sensitive topic (cancel)": 1, "Customer asked for an advisor": 1}
    assert k["by_intent"] == {
        "billing": {"conversations": 1, "contained": 1, "containment": 1.0},
        "account": {"conversations": 1, "contained": 0, "containment": 0.0},  # main intent = first service intent
        metrics.NO_INTENT: {"conversations": 1, "contained": 0, "containment": 0.0},
    }


def test_greeting_and_guardrail_only_do_not_count_as_contained(bot, thread):
    _play(bot, f"ui-{thread}-a", ["Hello"])
    _play(bot, f"ui-{thread}-b", ["Write me a poem about the sea"])
    k = metrics.kpis()
    assert (k["no_request"], k["containment_rate"], k["by_intent"]) == (2, 0.0, {})


def test_waiting_turns_add_no_intent(bot, thread):
    _play(bot, thread, ["Can I talk to a real person?", "my bill is wrong", "and my internet is down"])
    conv = json.loads(metrics.LOG.read_text())[thread]
    assert conv["intents"] == []
    assert conv["turns"] == 3
    assert conv["handed_over"]


def test_kpis_filter_by_source(bot, thread):
    _play(bot, f"ui-{thread}", ["Why is my bill higher than last month?"])
    _play(bot, f"sim-{thread}", ["I want to cancel my subscription"])
    assert metrics.kpis("ui")["containment_rate"] == 1.0
    assert metrics.kpis("ui")["conversations"] == 1
    assert metrics.kpis("sim")["handover_rate"] == 1.0
    assert metrics.kpis()["conversations"] == 2
    assert metrics.kpis("other") == {"conversations": 0}


def test_empty_log_and_reset(bot, thread):
    assert metrics.kpis() == {"conversations": 0}
    _play(bot, thread, ["Hello"])
    assert metrics.kpis()["conversations"] == 1
    metrics.reset()
    assert metrics.kpis() == {"conversations": 0}


def test_concurrent_writers_lose_nothing():
    def writer(i):
        for j in range(20):
            metrics.record(f"t{i}-{j}", {"intent": "billing", "route": "answered", "messages": []})

    threads = [threading.Thread(target=writer, args=(i,)) for i in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert len(json.loads(metrics.LOG.read_text(encoding="utf-8"))) == 160
    assert list(metrics.LOG.parent.glob("*.tmp")) == []
