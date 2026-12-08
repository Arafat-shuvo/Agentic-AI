"""A dependency-light educational RAG baseline using lexical overlap retrieval."""
from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-zA-Z0-9_]+", text.lower())


@dataclass
class Document:
    text: str
    source: str = "unknown"


class SimpleRetriever:
    """Baseline retriever for learning; replace with embeddings for semantic search."""

    def __init__(self, documents: list[Document]) -> None:
        self.documents = documents

    def search(self, query: str, top_k: int = 3) -> list[Document]:
        if top_k < 1:
            raise ValueError("top_k must be positive")
        query_terms = set(tokenize(query))
        scored = []
        for doc in self.documents:
            counts = Counter(tokenize(doc.text))
            score = sum(counts[t] for t in query_terms)
            if score:
                scored.append((score, doc))
        scored.sort(key=lambda item: item[0], reverse=True)
        return [doc for _, doc in scored[:top_k]]


def build_context(query: str, retriever: SimpleRetriever, top_k: int = 3) -> str:
    hits = retriever.search(query, top_k=top_k)
    if not hits:
        return "No matching local documents were found."
    return "\n\n".join(f"[Source: {doc.source}]\n{doc.text}" for doc in hits)
