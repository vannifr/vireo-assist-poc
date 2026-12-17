"""Vireo Customer Assist POC: chat UI, 'under the hood' panel, KPI view and flow diagram.

    streamlit run streamlit_app.py
"""
import uuid

import pandas as pd
import streamlit as st
from langchain_core.messages import HumanMessage

import simulate
from app import metrics
from app.graph import CONFIDENCE_THRESHOLD, FRUSTRATION_LIMIT, Assistant
from app.llm import describe, get_llm

st.set_page_config(page_title="Vireo Customer Assist POC", page_icon="💬", layout="wide")

# Sidebar buttons: the scenarios of scenarios.yaml that belong to a DEMO_SCRIPT.md step, in step order.
DEMO_SCENARIOS = sorted((s for s in simulate.load_scenarios() if "demo_step" in s), key=lambda s: s["demo_step"])
SOURCES = {"All conversations": None, "Chats in this app (ui)": "ui", "Scripted conversations (sim)": "sim"}

FLOW = """digraph {
  rankdir=TB; nodesep=.4; ranksep=.5; node [shape=box, style="rounded,filled", fillcolor="#eef6f2", fontname="Helvetica", fontsize=13]; edge [fontname="Helvetica", fontsize=11];
  start [shape=circle, label="", width=.2, fillcolor="#222"];
  classify [label="Classify\\nintent · sentiment\\nsensitive · wants human"];
  retrieve [label="Retrieve\\nhelp-centre passages"];
  answer [label="Answer\\ngrounded in passages"];
  handover [label="Human handover\\n+ summary for agent", fillcolor="#ffe3d6"];
  guardrail [label="Guardrail\\noff-topic refusal", fillcolor="#fff4cc"];
  greet [label="Greet"]; waiting [label="Advisor on the way"];
  end [shape=doublecircle, label="", width=.15, fillcolor="#222"];
  start -> classify;
  classify -> retrieve [label="service question"];
  classify -> handover [label="asks human / sensitive / frustrated"];
  classify -> guardrail [label="off-topic"]; classify -> greet; classify -> waiting [label="already handed over"];
  retrieve -> answer [label="confidence ok"]; retrieve -> handover [label="low confidence"];
  answer -> end; answer -> handover [label="not in KB"];
  handover -> end; guardrail -> end; greet -> end; waiting -> end;
}"""


@st.cache_resource
def load_bot() -> Assistant:
    return Assistant(get_llm())


bot = load_bot()
if "thread" not in st.session_state:
    st.session_state.thread = f"ui-{uuid.uuid4().hex[:8]}"
    st.session_state.state = {}


def send(text: str) -> None:
    state = bot.chat(st.session_state.thread, text)
    metrics.record(st.session_state.thread, state)
    st.session_state.state = state


# ---------------------------------------------------------------- sidebar
with st.sidebar:
    st.title("Vireo Customer Assist")
    st.caption("Proof of concept · fictional telecom brand")
    st.info(describe(bot.llm))
    if st.button("New conversation", width="stretch"):
        st.session_state.thread = f"ui-{uuid.uuid4().hex[:8]}"
        st.session_state.state = {}
        st.rerun()
    st.subheader("Try a scenario")
    st.caption("Each button starts a new conversation and plays the whole scenario.")
    for sc in DEMO_SCENARIOS:
        if st.button(f"{sc['demo_step']}. " + " → ".join(sc["turns"]), key=sc["id"], width="stretch"):
            st.session_state.thread, st.session_state.state = simulate.play(bot, sc["turns"], prefix="ui")
            st.rerun()
    st.subheader("Knowledge base")
    for a in bot.kb.articles:
        st.markdown(f"- {a}")

chat_tab, kpi_tab, flow_tab = st.tabs(["Chat", "KPIs", "Flow"])

# ---------------------------------------------------------------- chat
with chat_tab:
    state = st.session_state.state
    left, right = st.columns([3, 2], gap="large")
    with left:
        if not state.get("messages"):
            st.chat_message("assistant").write(
                "Hi, I'm Vira, Vireo's AI assistant. How can I help you today?"
            )
            st.caption("Proof of concept: do not enter personal data (names, addresses, account numbers).")
        for m in state.get("messages", []):
            role = "user" if isinstance(m, HumanMessage) else "assistant"
            st.chat_message(role).write(m.content)
        if state.get("handed_over"):
            st.warning("Conversation handed over to a human advisor")

    with right:
        st.subheader("Under the hood")
        if not state:
            st.caption("Send a message to see how the bot decides what to do.")
        else:
            c1, c2, c3 = st.columns(3)
            for col, label, value in [
                (c1, "Intent", state.get("intent", "-")),
                (c2, "Sentiment", state.get("sentiment", "-")),
                (c3, "Frustration", f"{state.get('frustration', 0)} / {FRUSTRATION_LIMIT}"),
            ]:
                col.caption(label)
                col.markdown(f"**{value}**")
            if state.get("llm_fallback"):
                st.warning(f"LLM call failed ({state['llm_fallback']}); this turn used the offline rules.")
            route = state.get("route", "-")
            st.markdown(f"**Route taken:** `{route}`")
            if state.get("search_query"):
                st.markdown(f"**Search query:** {state['search_query']}")
            if state.get("passages"):
                conf = state.get("confidence", 0)
                st.markdown(f"**Retrieval confidence:** {conf:.2f} (threshold {CONFIDENCE_THRESHOLD})")
                st.progress(min(conf / 0.5, 1.0))
                with st.expander("Retrieved passages", expanded=False):
                    for p in state["passages"]:
                        st.markdown(f"**{p['article']}** · score {p['score']}")
                        st.caption(p["text"])
            if state.get("handed_over"):
                st.markdown("#### Handover to advisor")
                st.markdown(f"**Reason:** {state.get('handover_reason')}")
                st.text_area("Summary passed to the advisor", state.get("agent_summary", ""), height=130,
                             disabled=True)

    if prompt := st.chat_input("Type your question"):
        send(prompt)
        st.rerun()

# ---------------------------------------------------------------- KPIs
with kpi_tab:
    b1, b2, b3 = st.columns([1, 1, 3])
    if b1.button("Run sample conversations"):
        with st.spinner("Running scripted conversations..."):
            simulate.run(bot)
        st.rerun()
    if b2.button("Reset log"):
        metrics.reset()
        st.rerun()
    k = metrics.kpis(SOURCES[b3.selectbox("Source", list(SOURCES), label_visibility="collapsed")])

    if k["conversations"] == 0:
        st.caption("No conversations yet. Chat with the bot or run the sample conversations.")
    else:
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Conversations", k["conversations"])
        m2.metric("Containment rate", f"{k['containment_rate']:.0%}", help="Conversations answered from the knowledge base without a handover, as a share of "
                       "conversations with a service request (answered or handed over). Greeting-only and "
                       f"off-topic-only conversations are left out ({k['no_request']} here).")
        m3.metric("Handover rate", f"{k['handover_rate']:.0%}")
        m4.metric("Avg. customer turns", k["avg_turns"])

        g1, g2 = st.columns(2)
        with g1:
            st.markdown("**Why conversations went to an advisor**")
            if k["handover_reasons"]:
                top = max(k["handover_reasons"].values())
                for reason, count in k["handover_reasons"].items():
                    st.progress(count / top, text=f"{reason}: {count}")
            else:
                st.caption("No handovers yet.")
        with g2:
            st.markdown("**Containment by intent**")
            if k["by_intent"]:
                df = pd.DataFrame(k["by_intent"]).T[["conversations", "contained", "containment"]]
                df["containment"] = (df["containment"] * 100).round().astype(int).astype(str) + "%"
                st.dataframe(df, width="stretch")
            else:
                st.caption("No conversations with a service request yet.")
        st.caption("Low-confidence handovers show where the knowledge base needs new content; "
                   "sensitive and frustration handovers are deliberate and should stay.")

# ---------------------------------------------------------------- flow
with flow_tab:
    st.markdown("The bot is a LangGraph state machine. Each customer message runs through it once; "
                "the conversation state (messages, frustration count, handover) is kept per thread.")
    st.graphviz_chart(FLOW, width="stretch")
