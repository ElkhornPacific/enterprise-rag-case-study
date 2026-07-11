"""End-to-end local RAG demo pipeline."""

from __future__ import annotations

from pathlib import Path

from .chunking import chunk_document
from .extraction import load_documents
from .generation import build_grounded_answer, build_grounded_payload
from .retrieval import LocalVectorIndex


def build_demo_index(sample_docs_dir: str | Path = "sample_docs", tenant_id: str = "demo-tenant") -> LocalVectorIndex:
    docs = load_documents(sample_docs_dir, tenant_id=tenant_id)
    index = LocalVectorIndex()
    for doc in docs:
        index.add_chunks(chunk_document(doc))
    return index


def answer_question(
    question: str,
    sample_docs_dir: str | Path = "sample_docs",
    tenant_id: str = "demo-tenant",
    top_k: int = 3,
) -> str:
    index = build_demo_index(sample_docs_dir, tenant_id=tenant_id)
    results = index.search(question, tenant_id=tenant_id, top_k=top_k)
    return build_grounded_answer(question, results)


def answer_question_payload(
    question: str,
    sample_docs_dir: str | Path = "sample_docs",
    tenant_id: str = "demo-tenant",
    top_k: int = 5,
) -> dict:
    index = build_demo_index(sample_docs_dir, tenant_id=tenant_id)
    results = index.search(question, tenant_id=tenant_id, top_k=top_k)
    return build_grounded_payload(question, results)


def search_documents(
    query: str,
    sample_docs_dir: str | Path = "sample_docs",
    tenant_id: str = "demo-tenant",
    top_k: int = 8,
) -> list[dict]:
    index = build_demo_index(sample_docs_dir, tenant_id=tenant_id)
    results = index.search(query, tenant_id=tenant_id, top_k=top_k)
    return [
        {
            "file_name": result.chunk.title,
            "file_id": result.chunk.doc_id,
            "file_type": result.chunk.metadata.get("file_type", ".md"),
            "score": result.score,
            "synced_at": "local demo corpus",
            "text": result.chunk.text,
            "source_path": result.chunk.source_path,
        }
        for result in results
    ]
