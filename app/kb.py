"""Knowledge base: loads help articles and retrieves the most relevant passages.

Uses TF-IDF so the POC runs without an embeddings API. In production this would be
a vector store (e.g. pgvector, Azure AI Search) with embeddings and the real help centre.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import yaml
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

KB_DIR = Path(__file__).resolve().parent.parent / "kb"
INTENT_BOOST = 0.1  # ranking bonus for passages of the classified intent


@dataclass
class Passage:
    article: str  # article title
    intent: str
    text: str
    score: float = 0.0


_FRONT_MATTER = re.compile(r"\A---[ \t]*\n(?P<front>.*?)\n---[ \t]*\n(?P<body>.*)\Z", re.DOTALL)


def _load() -> list[Passage]:
    passages: list[Passage] = []
    for path in sorted(KB_DIR.glob("*.md")):
        raw = path.read_text(encoding="utf-8")
        # Front matter is the block between the first two lines that are exactly "---";
        # a "---" rule further down in the body is content.
        match = _FRONT_MATTER.match(raw)
        if not match:
            raise ValueError(f"{path}: missing front matter (expected '---' / title / intent / '---')")
        try:
            meta = yaml.safe_load(match["front"])
        except yaml.YAMLError as exc:
            raise ValueError(f"{path}: front matter is not valid YAML ({exc})") from exc
        if not isinstance(meta, dict) or not meta.get("title") or not meta.get("intent"):
            raise ValueError(f"{path}: front matter needs a non-empty 'title' and 'intent'")
        title, intent, body = str(meta["title"]).strip(), str(meta["intent"]).strip(), match["body"]
        for para in (p.strip() for p in body.strip().split("\n\n")):
            if para:
                passages.append(Passage(title, intent, para))
    if not passages:
        raise ValueError(f"{KB_DIR}: no help articles with content found (*.md)")
    return passages


class KnowledgeBase:
    def __init__(self) -> None:
        self.passages = _load()
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english", sublinear_tf=True)
        corpus = [f"{p.article} {p.text}" for p in self.passages]
        self.matrix = self.vectorizer.fit_transform(corpus)

    def search(self, query: str, k: int = 3, intent: str | None = None, min_score: float = 0.0) -> list[Passage]:
        """Return the k best passages; Passage.score is always the raw cosine similarity.

        Passages of the classified intent get a ranking boost of INTENT_BOOST, but only when their
        raw score is at least min_score. A caller that passes its confidence threshold as min_score
        therefore gets a first hit below the threshold only when no passage reaches it, so the
        reported confidence and the answer source cannot disagree.
        """
        scores = cosine_similarity(self.vectorizer.transform([query]), self.matrix)[0]
        order = sorted(
            range(len(self.passages)),
            key=lambda i: scores[i] + (
                INTENT_BOOST if intent and self.passages[i].intent == intent and scores[i] >= min_score else 0.0
            ),
            reverse=True,
        )
        return [
            Passage(self.passages[i].article, self.passages[i].intent, self.passages[i].text, float(scores[i]))
            for i in order[:k]
        ]

    @property
    def articles(self) -> list[str]:
        return sorted({p.article for p in self.passages})
