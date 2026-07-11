"""Local hybrid retrieval with tenant filtering."""

from __future__ import annotations

import re

from .embeddings import LocalHashEmbeddingModel, cosine_similarity
from .models import Chunk, SearchResult

TOKEN_RE = re.compile(r"[a-z0-9]+")
STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "does", "for",
    "from", "how", "in", "is", "it", "of", "on", "or", "should", "the",
    "this", "to", "what", "when", "where", "which", "who", "why", "with",
}


class LocalVectorIndex:
    def __init__(self, embedding_model: LocalHashEmbeddingModel | None = None) -> None:
        self.embedding_model = embedding_model or LocalHashEmbeddingModel()
        self._records: list[tuple[Chunk, list[float], set[str], str]] = []

    def add_chunks(self, chunks: list[Chunk]) -> None:
        for chunk in chunks:
            searchable_text = f"{chunk.title} {chunk.text}"
            self._records.append(
                (
                    chunk,
                    self.embedding_model.embed(searchable_text),
                    _tokens(searchable_text),
                    _normalize_text(searchable_text),
                )
            )

    def search(self, query: str, tenant_id: str = "demo-tenant", top_k: int = 4) -> list[SearchResult]:
        query_terms = _tokens(query)
        query_text = _normalize_text(query)
        query_vector = self.embedding_model.embed(query)
        results = []
        for chunk, vector, chunk_terms, chunk_text in self._records:
            if chunk.tenant_id != tenant_id:
                continue
            lexical_score = _lexical_score(query_terms, query_text, chunk_terms, chunk_text)
            if lexical_score <= 0:
                continue
            semantic_score = max(cosine_similarity(query_vector, vector), 0.0)
            score = lexical_score + (semantic_score * 0.12)
            results.append(SearchResult(chunk=chunk, score=score))
        results.sort(key=lambda result: result.score, reverse=True)
        return results[:top_k]


def _tokens(text: str) -> set[str]:
    return {
        token
        for token in TOKEN_RE.findall(text.lower())
        if token not in STOPWORDS and len(token) > 2
    }


def _normalize_text(text: str) -> str:
    return " ".join(TOKEN_RE.findall(text.lower()))


def _lexical_score(
    query_terms: set[str],
    query_text: str,
    chunk_terms: set[str],
    chunk_text: str,
) -> float:
    if not query_terms:
        return 0.0
    overlap = query_terms & chunk_terms
    coverage = len(overlap) / len(query_terms)
    density = len(overlap) / max(len(chunk_terms), 1)
    phrase_bonus = 0.0
    if query_text and query_text in chunk_text:
        phrase_bonus += 0.5
    for term in overlap:
        if f" {term} " in f" {chunk_text} ":
            phrase_bonus += 0.03
    return coverage + density + min(phrase_bonus, 0.65)
