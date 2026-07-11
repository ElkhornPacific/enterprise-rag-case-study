from pathlib import Path

from src.rag_core.chunking import chunk_document
from src.rag_core.extraction import extract_document
from src.rag_core.generation import build_grounded_answer
from src.rag_core.models import Document
from src.rag_core.pipeline import answer_question, build_demo_index
from src.rag_core.retrieval import LocalVectorIndex
from src.rag_core.sharepoint_delta import DeltaItem, DeltaPage, replay_pages


def test_extract_markdown_document():
    doc = extract_document(Path("sample_docs/grounding.md"))
    assert doc.title == "Source-Grounded Answers"
    assert "source metadata" in doc.text
    assert doc.tenant_id == "demo-tenant"


def test_chunk_document_adds_metadata():
    doc = Document(
        doc_id="demo",
        title="Demo",
        text="one two three four five six",
        source_path=Path("demo.md"),
        tenant_id="tenant-a",
    )
    chunks = chunk_document(doc, max_words=3, overlap_words=1)
    assert [chunk.chunk_id for chunk in chunks] == ["demo-1", "demo-2", "demo-3"]
    assert all(chunk.tenant_id == "tenant-a" for chunk in chunks)


def test_local_retrieval_filters_by_tenant():
    index = LocalVectorIndex()
    tenant_a = Document("a", "Tenant A", "alpha grounding citation", Path("a.md"), "tenant-a")
    tenant_b = Document("b", "Tenant B", "alpha private unrelated", Path("b.md"), "tenant-b")
    index.add_chunks(chunk_document(tenant_a))
    index.add_chunks(chunk_document(tenant_b))

    results = index.search("alpha", tenant_id="tenant-a")

    assert results
    assert {result.chunk.tenant_id for result in results} == {"tenant-a"}


def test_demo_answer_includes_sources():
    answer = answer_question("How does the system keep answers grounded?")
    assert "Supporting evidence:" in answer
    assert "Source-Grounded Answers" in answer


def test_build_grounded_answer_handles_no_results():
    assert "No relevant demo documents" in build_grounded_answer("missing", [])


def test_demo_index_loads_sample_docs():
    index = build_demo_index()
    results = index.search("replay stale index")
    assert results[0].chunk.title in {"Operational Lessons", "Source-Grounded Answers"}


def test_expanded_corpus_retrieves_enterprise_scenarios():
    index = build_demo_index()
    results = index.search("What UI behavior builds trust with users?")
    titles = {result.chunk.title for result in results}
    assert "Customer Discovery Notes" in titles


def test_sharepoint_delta_replay_concept():
    pages = [
        DeltaPage([DeltaItem("1", "alpha"), DeltaItem("2", "beta")], next_token="next"),
        DeltaPage([DeltaItem("1", "alpha", deleted=True), DeltaItem("3", "gamma")], next_token=None),
    ]
    assert replay_pages(pages) == {"2", "3"}
