"""UI smoke path (CR-025, CR-029): the Streamlit app starts offline and the scenario buttons work."""
import pytest
import simulate

streamlit_testing = pytest.importorskip("streamlit.testing.v1")
ROOT = __import__("pathlib").Path(__file__).resolve().parent.parent


def _app():
    at = streamlit_testing.AppTest.from_file(str(ROOT / "streamlit_app.py"), default_timeout=60)
    at.run()
    assert not at.exception
    return at


def _button(at, start):
    return next(b for b in at.sidebar.button if b.label.startswith(start))


def test_app_starts_offline_and_discloses_ai():
    at = _app()
    assert at.sidebar.info[0].value == "Offline demo mode (no API key)"
    assert "AI assistant" in at.chat_message[0].markdown[0].value
    assert any("do not enter personal data" in c.value for c in at.caption)


def test_demo_buttons_play_each_scenario_in_a_new_conversation():
    at = _app()
    _button(at, "3.").click().run()  # frustration: two turns in one conversation
    assert not at.exception
    assert at.session_state.state["handover_reason"] == "Customer frustration detected on repeated turns"
    assert len(at.session_state.state["messages"]) == 4
    _button(at, "5.").click().run()  # the next button must not land in the handed-over conversation
    assert not at.exception
    assert at.session_state.state["route"] == "guardrail"
    assert not at.session_state.state.get("handed_over")
    _button(at, "1.").click().run()
    assert at.session_state.state["route"] == "answered"
    assert any("Retrieval confidence" in m.value for m in at.markdown)


def test_kpi_tab_after_sample_conversations():
    at = _app()
    next(b for b in at.button if b.label == "Run sample conversations").click().run()
    assert not at.exception
    labels = {m.label: m.value for m in at.metric}
    routes = [sc["expect"]["route"] for sc in simulate.load_scenarios()]
    contained = routes.count("answered") / (routes.count("answered") + routes.count("handover"))
    assert labels["Conversations"] == str(len(routes))
    assert labels["Containment rate"] == f"{contained:.0%}"
