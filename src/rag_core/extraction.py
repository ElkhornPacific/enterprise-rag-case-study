"""Document extraction helpers for safe sample documents."""

from __future__ import annotations

from pathlib import Path

from .models import Document


def extract_document(path: str | Path, tenant_id: str = "demo-tenant") -> Document:
    source_path = Path(path)
    suffix = source_path.suffix.lower()

    if suffix in {".md", ".txt"}:
        text = source_path.read_text(encoding="utf-8")
    elif suffix == ".docx":
        text = _extract_docx(source_path)
    elif suffix == ".xlsx":
        text = _extract_xlsx(source_path)
    elif suffix == ".pdf":
        text = _extract_pdf(source_path)
    else:
        raise ValueError(f"Unsupported document type: {suffix}")

    return Document(
        doc_id=source_path.stem,
        title=_title_from_text(text, source_path.stem),
        text=text.strip(),
        source_path=source_path,
        tenant_id=tenant_id,
        metadata={"file_type": suffix or "unknown"},
    )


def load_documents(folder: str | Path, tenant_id: str = "demo-tenant") -> list[Document]:
    root = Path(folder)
    paths = sorted(
        p for p in root.iterdir()
        if p.is_file()
        and p.name.lower() != "readme.md"
        and p.suffix.lower() in {".md", ".txt", ".docx", ".xlsx", ".pdf"}
    )
    return [extract_document(path, tenant_id=tenant_id) for path in paths]


def _title_from_text(text: str, fallback: str) -> str:
    for line in text.splitlines():
        cleaned = line.strip("# ").strip()
        if cleaned:
            return cleaned
    return fallback.replace("-", " ").replace("_", " ").title()


def _extract_docx(path: Path) -> str:
    try:
        from docx import Document as DocxDocument
    except ImportError as exc:  # pragma: no cover - dependency is optional at import time
        raise RuntimeError("python-docx is required to extract DOCX files") from exc

    doc = DocxDocument(path)
    return "\n".join(p.text for p in doc.paragraphs if p.text.strip())


def _extract_xlsx(path: Path) -> str:
    try:
        from openpyxl import load_workbook
    except ImportError as exc:  # pragma: no cover
        raise RuntimeError("openpyxl is required to extract Excel files") from exc

    wb = load_workbook(path, read_only=True, data_only=True)
    lines: list[str] = []
    for sheet in wb.worksheets:
        lines.append(f"Sheet: {sheet.title}")
        for row in sheet.iter_rows(values_only=True):
            values = [str(value) for value in row if value is not None]
            if values:
                lines.append(" | ".join(values))
    return "\n".join(lines)


def _extract_pdf(path: Path) -> str:
    try:
        from pypdf import PdfReader
    except ImportError as exc:  # pragma: no cover
        raise RuntimeError("pypdf is required to extract PDF files") from exc

    reader = PdfReader(str(path))
    return "\n".join(page.extract_text() or "" for page in reader.pages)
