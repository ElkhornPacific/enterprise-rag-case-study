"""Stdlib verification path for environments without pytest."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.rag_core.chunking import chunk_document
from src.rag_core.extraction import extract_document
from src.rag_core.generation import build_grounded_answer
from src.rag_core.models import Document
from src.rag_core.pipeline import answer_question, build_demo_index, search_documents
from src.rag_core.retrieval import LocalVectorIndex
from src.rag_core.sharepoint_delta import DeltaItem, DeltaPage, replay_pages


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    doc = extract_document(Path("sample_docs/grounding.md"))
    check(doc.title == "Source-Grounded Answers", "markdown title extraction failed")
    check("source metadata" in doc.text, "markdown body extraction failed")

    chunk_doc = Document("demo", "Demo", "one two three four five six", Path("demo.md"), "tenant-a")
    chunks = chunk_document(chunk_doc, max_words=3, overlap_words=1)
    check([chunk.chunk_id for chunk in chunks] == ["demo-1", "demo-2", "demo-3"], "chunk ids failed")

    index = LocalVectorIndex()
    index.add_chunks(chunk_document(Document("a", "Tenant A", "alpha grounding citation", Path("a.md"), "tenant-a")))
    index.add_chunks(chunk_document(Document("b", "Tenant B", "alpha private unrelated", Path("b.md"), "tenant-b")))
    results = index.search("alpha", tenant_id="tenant-a")
    check(results and {result.chunk.tenant_id for result in results} == {"tenant-a"}, "tenant filter failed")

    answer = answer_question("How does the system keep answers grounded?")
    check("Supporting evidence:" in answer and "Source-Grounded Answers" in answer, "demo answer failed")
    check("No relevant demo documents" in build_grounded_answer("missing", []), "empty answer failed")
    check(build_demo_index().search("replay stale index"), "demo index failed")
    scenario_titles = {result.chunk.title for result in build_demo_index().search("What UI behavior builds trust with users?")}
    check("Customer Discovery Notes" in scenario_titles, "expanded scenario retrieval failed")
    search_results = search_documents("publication security requirements")
    check(
        search_results and "Document Intelligence Security Policy" in {item["file_name"] for item in search_results},
        "search documents failed",
    )

    pages = [
        DeltaPage([DeltaItem("1", "alpha"), DeltaItem("2", "beta")], next_token="next"),
        DeltaPage([DeltaItem("1", "alpha", deleted=True), DeltaItem("3", "gamma")], next_token=None),
    ]
    check(replay_pages(pages) == {"2", "3"}, "delta replay failed")
    print("local checks passed")


if __name__ == "__main__":
    main()
