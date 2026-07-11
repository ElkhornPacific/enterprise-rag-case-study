# Scrub Inventory

## Preserve In Sanitized Form

- `src/processing/extractors/`
  - Preserve DOCX, PDF, Excel, and text extraction examples.
- `src/processing/chunking/chunker.py`
  - Preserve chunking behavior and tests.
- `src/processing/bedrock_client.py`
  - Preserve as an optional embedding provider adapter.
- `src/search/query.py`
  - Preserve source-grounded retrieval flow in simplified form.
- `src/search/vector_db.py`
  - Preserve Pinecone adapter concepts as optional provider code.
- `src/summarization/claude_summarizer.py`
  - Preserve source-grounded generation concepts with a demo fallback.
- Legacy source delta-sync code
  - Generalize into SharePoint delta-sync concepts.
- `src/tenant/`
  - Preserve tenant-scoping ideas with fake demo tenant values.
- `tests/`
  - Preserve tests that validate local extraction, chunking, retrieval, source attribution, and tenant scoping.

## Remove From Public Snapshot

- `AGENT_INSTRUCTIONS.md`
- `PROJECT_STATUS.md`
- `.cursor/`
- Branded logo assets
- `docs/audit/`
- Internal planning/status docs that name private people or operational decisions
- Host access and deployment scripts
- Manual scripts that target live Microsoft Graph, cloud storage, vector DB, or model-provider services
- Top-level ad hoc live-service test files

## Rewrite Before Publication

- `README.md`
- `.env.example`
- `config/tenants.json`
- `templates/index.html`
- `docs/Architecture.md`
- `docs/PRD.md`, `docs/Implementation-Plan.md`, and `docs/Tasks.md` if retained
- Tests that still mock or mention providers no longer used in the public flow
- Provider setup docs so optional services are clearly separated from local demo mode

## Candidate Public Docs

- `docs/architecture.md`
- `docs/product-decisions.md`
- `docs/security-and-privacy.md`
- `docs/operational-lessons.md`
- `docs/release-checklist.md`
