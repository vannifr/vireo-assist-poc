"""Shared fixtures: tests never use a real API key and never write the real KPI log."""
import sys
import uuid
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # project root, for `import simulate`

from app import metrics  # noqa: E402
from app.graph import Assistant, Classification, _classify_offline  # noqa: E402


@pytest.fixture(autouse=True)
def isolated(monkeypatch, tmp_path):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.setattr(metrics, "LOG", tmp_path / "conversations.json")


@pytest.fixture
def thread():
    return f"t-{uuid.uuid4().hex[:8]}"


@pytest.fixture(scope="session")
def bot():
    return Assistant(llm=None)


class StubLLM:
    """Chat model double. classification: a Classification, None (use the offline rules), or an
    Exception to raise; reply: text, content-block list, or an Exception to raise."""

    def __init__(self, reply="stub answer", classification=None):
        self.reply, self.classification, self.calls = reply, classification, []

    def with_structured_output(self, schema, method=None):
        outer = self
        outer.structured_method = method

        class Runner:
            def invoke(self, messages):
                outer.calls.append(("classify", messages))
                if isinstance(outer.classification, Exception):
                    raise outer.classification
                if outer.classification == "none":
                    return None
                return outer.classification or _classify_offline(messages[-1].content)

        return Runner()

    def invoke(self, messages):
        from langchain_core.messages import AIMessage

        self.calls.append(("invoke", messages))
        if isinstance(self.reply, Exception):
            raise self.reply
        return AIMessage(self.reply)


MOVING = Classification(intent="moving", sentiment="neutral", wants_human=False, sensitive=False,
                        search_query="moving house new address")
