# Enterprise RAG Case Study

This repository is a sanitized, production-derived case study of an enterprise document intelligence RAG system. The original production system remains private because it connected to confidential document stores and cloud infrastructure.

The public version preserves the important engineering ideas: document ingestion, text extraction, chunking, embeddings, retrieval, reranking, source-grounded generation, tenant scoping, and operational lessons from syncing enterprise document libraries.

## Demo Boundary

This repository is designed to showcase the product and engineering work without exposing confidential material. The browser demo preserves the production-derived UI and interaction model: search, filters, source results, RAG/Explain/Wisdom modes, summaries, scores, and metadata. The backend is intentionally replaced with a synthetic local corpus and deterministic retrieval so the project can run safely without private documents, Pinecone, Bedrock, SharePoint, secrets, network calls, or paid LLM tokens.

In short: same product shape, safe simulated backend.

## What This Demonstrates

- Microsoft Graph / SharePoint delta-sync concepts
- DOCX, PDF, Excel, and text extraction
- Chunking and metadata creation
- Optional AWS Bedrock embedding and generation adapters
- Optional Pinecone vector retrieval adapter
- Deterministic local demo retrieval without private credentials
- Browser search UI modeled on the production-derived RAG workflow
- Source-grounded answers with citations, coverage notes, and limits
- Tenant-scoped retrieval patterns
- Privacy and publication-safety practices for production-derived portfolio work

## Architecture

```text
Synthetic sample docs
        |
        v
Extraction -> Chunking -> Local deterministic embeddings -> Retrieval
        |                                                   |
        +---------------- source metadata ------------------+
                                                            |
                                                            v
                                           Source-grounded demo answer
```

Optional provider adapters can be configured for production-style experiments, but the default demo and tests do not require Microsoft, AWS, Pinecone, Claude, or any private credentials.

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
python -m src.demo_app.cli "How does the system keep answers grounded?"
python -m pytest
```

Launch the browser demo with:

```bash
python -m uvicorn app:app --reload
```

Then open `http://127.0.0.1:8000` and search the synthetic local corpus. The browser demo preserves the production-derived flow: search filters, RAG/Explain/Wisdom modes, summary panels, scores, and result cards.

If `pytest` is not installed in the active interpreter, the same credential-free core checks can be run with:

```bash
python tests/run_local_checks.py
```

On macOS/Linux, activate the environment with:

```bash
source .venv/bin/activate
```

## Repository Map

- `case-study/` - portfolio case-study narrative
- `case-study/enterprise-document-intelligence-rag-system-v1.0.pdf` - approved PDF case study
- `docs/Architecture.md` - sanitized architecture overview
- `docs/product-decisions.md` - product and engineering tradeoffs
- `docs/security-and-privacy.md` - scrub boundary and privacy model
- `docs/operational-lessons.md` - production-derived lessons in generalized form
- `sample_docs/` - synthetic demo corpus
- `src/rag_core/` - credential-free RAG core and optional provider boundaries
- `src/demo_app/` - local demo entry points
- `tests/` - credential-free tests

## Optional Providers

The public demo works locally by default. Optional adapters can be wired to real services through environment variables when you want to experiment with provider-backed retrieval or generation.

See `.env.example` for placeholder-only configuration. Do not place real secrets in this repository.

## Privacy Boundary

This repo does not include:

- Private customer documents
- Client branding or domains
- Real tenant IDs, bucket names, account names, hostnames, or token files
- Production deployment scripts
- Private git history from the original working repo

The publication checklist is maintained in `docs/release-checklist.md`.

## Case Study PDF

The approved PDF case study is available at:

`case-study/enterprise-document-intelligence-rag-system-v1.0.pdf`
