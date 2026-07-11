"""Tiny optional FastAPI wrapper around the local demo pipeline."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from src.rag_core.pipeline import answer_question_payload, search_documents

app = FastAPI(title="Enterprise Document Intelligence Demo")
templates = Jinja2Templates(directory=str(Path(__file__).resolve().parents[2] / "templates"))


@app.get("/", response_class=HTMLResponse)
def index(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "query": "",
            "results": None,
            "summaries": [],
            "summarize_rag": True,
            "summarize_explain": False,
            "summarize_wisdom": False,
            "summary_model": "local",
            "last_sync": "local demo corpus",
            "tenant_id": "demo-tenant",
        },
    )


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "mode": "local-demo"}


@app.get("/answer")
def answer(q: str, tenant_id: str = "demo-tenant") -> dict:
    return answer_question_payload(q, tenant_id=tenant_id)


@app.post("/search", response_class=HTMLResponse)
def search(
    request: Request,
    query: str = Form(""),
    tenant_id: str = Form("demo-tenant"),
    file_type: str = Form("all"),
    min_score: float = Form(0.0),
    summarize_rag: bool = Form(False),
    summarize_explain: bool = Form(False),
    summarize_wisdom: bool = Form(False),
    summary_model: str = Form("local"),
) -> HTMLResponse:
    results = search_documents(query, tenant_id=tenant_id) if query.strip() else []
    if file_type != "all":
        results = [result for result in results if result["file_type"] == file_type]
    results = [result for result in results if result["score"] >= min_score]

    selected_modes = [
        ("rag", "RAG Summary", summarize_rag),
        ("explain", "Explain", summarize_explain),
        ("wisdom", "Wisdom", summarize_wisdom),
    ]
    summaries = []
    for mode, title, enabled in selected_modes:
        if not enabled:
            continue
        payload = answer_question_payload(query, tenant_id=tenant_id, top_k=5)
        summaries.append(
            {
                "mode": mode,
                "title": title,
                "answer": _mode_answer(mode, payload),
                "sources": payload["sources"],
                "limits": payload["limits"],
            }
        )

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "query": query,
            "results": results,
            "summaries": summaries,
            "summarize_rag": summarize_rag,
            "summarize_explain": summarize_explain,
            "summarize_wisdom": summarize_wisdom,
            "summary_model": summary_model,
            "last_sync": "local demo corpus",
            "tenant_id": tenant_id,
            "file_type": file_type,
            "min_score": min_score,
        },
    )


def _mode_answer(mode: str, payload: dict) -> str:
    if mode == "explain":
        return (
            payload["answer"]
            + "\n\nWhy this matters: the local demo exposes the retrieval trail, so a reviewer can inspect which documents support the answer."
        )
    if mode == "wisdom":
        return (
            payload["answer"]
            + "\n\nApplied guidance: use this mode to turn retrieved evidence into next-step recommendations while keeping limitations visible."
        )
    return payload["answer"]
