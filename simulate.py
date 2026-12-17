"""Runs the scripted conversations of scenarios.yaml through the bot to fill the KPI view.

    python simulate.py           # uses your LLM if a key is set, otherwise offline mode
    python simulate.py --reset   # clear the log first
"""
import sys
import uuid
from pathlib import Path

import yaml

from app import metrics
from app.graph import Assistant
from app.llm import describe, get_llm

SCENARIO_FILE = Path(__file__).resolve().parent / "scenarios.yaml"


def load_scenarios() -> list[dict]:
    """The scenario records (id, turns, expect, optional demo_step) from scenarios.yaml."""
    return yaml.safe_load(SCENARIO_FILE.read_text(encoding="utf-8"))["scenarios"]


def play(bot: Assistant, turns: list[str], prefix: str = "sim", on_turn=None) -> tuple[str, dict]:
    """Play one conversation in a new thread and record it; returns (thread id, final state)."""
    tid = f"{prefix}-{uuid.uuid4().hex[:8]}"
    state: dict = {}
    for text in turns:
        state = bot.chat(tid, text)
        metrics.record(tid, state)
        if on_turn:
            on_turn(text, state)
    return tid, state


def run(bot: Assistant, on_turn=None) -> None:
    """Play every scenario once."""
    for scenario in load_scenarios():
        play(bot, scenario["turns"], on_turn=on_turn)


def _print_turn(text: str, state: dict) -> None:
    print(f"\nCUSTOMER: {text}\n  intent={state['intent']} route={state['route']} "
          f"confidence={state.get('confidence')}\n  VIRA: {state['messages'][-1].content[:110]}...")
    if state.get("llm_fallback"):
        print(f"  !! LLM FALLBACK: {state['llm_fallback']}")
    if state["route"] == "handover":
        print(f"  >> HANDOVER: {state['handover_reason']}")


def main() -> None:
    if "--reset" in sys.argv:
        metrics.reset()
    bot = Assistant(get_llm())
    print(describe(bot.llm))
    run(bot, on_turn=_print_turn)
    print("\nKPIs:", metrics.kpis())


if __name__ == "__main__":
    main()
