"""The flow drawings must be the graph that runs (BL-05, CR-008): the Flow tab and docs/reference/flow.md."""
import re
from pathlib import Path

from app.graph import Assistant
from streamlit_app import FLOW

ROOT = Path(__file__).resolve().parent.parent
FLOW_DOC = ROOT / "docs" / "reference" / "flow.md"
BEGIN, END = "<!-- generated:begin -->", "<!-- generated:end -->"


def _graph_edges():
    g = Assistant(None).graph.get_graph()
    return {(e.source, e.target) for e in g.edges}


def test_flow_tab_has_exactly_the_edges_of_the_graph():
    names = {"start": "__start__", "end": "__end__"}
    drawn = {(names.get(a, a), names.get(b, b)) for a, b in re.findall(r"(\w+) -> (\w+)", FLOW)}
    assert drawn == _graph_edges()


def test_flow_reference_page_is_the_generated_diagram():
    text = FLOW_DOC.read_text(encoding="utf-8")
    block = text.split(BEGIN)[1].split(END)[0].strip()
    expected = "```mermaid\n" + Assistant(None).mermaid().strip() + "\n```"
    assert block == expected, "regenerate: see the first lines of docs/reference/flow.md"
