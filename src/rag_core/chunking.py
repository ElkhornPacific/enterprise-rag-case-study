"""Text chunking for source-grounded retrieval."""

from __future__ import annotations

from .models import Chunk, Document


def chunk_document(document: Document, max_words: int = 90, overlap_words: int = 15) -> list[Chunk]:
    if max_words <= 0:
        raise ValueError("max_words must be positive")
    if overlap_words < 0 or overlap_words >= max_words:
        raise ValueError("overlap_words must be non-negative and smaller than max_words")

    words = document.text.split()
    if not words:
        return []

    chunks: list[Chunk] = []
    start = 0
    chunk_number = 1
    while start < len(words):
        end = min(start + max_words, len(words))
        chunk_text = " ".join(words[start:end])
        chunks.append(
            Chunk(
                chunk_id=f"{document.doc_id}-{chunk_number}",
                doc_id=document.doc_id,
                title=document.title,
                text=chunk_text,
                source_path=str(document.source_path),
                tenant_id=document.tenant_id,
                metadata={**document.metadata, "chunk_number": chunk_number},
            )
        )
        if end == len(words):
            break
        start = end - overlap_words
        chunk_number += 1
    return chunks

