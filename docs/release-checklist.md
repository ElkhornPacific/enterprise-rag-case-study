# Release Checklist

Status: draft, not approved for publication.

## Publication Boundary

- [x] Current repo identified as private source material.
- [x] Public artifact identified as a clean-history sanitized snapshot.
- [x] Target public structure documented.
- [x] Clean-history public file snapshot created at `D:\Codex\Job GH Portfolio\output\enterprise-rag-case-study-public-snapshot`.

## Inventory

- [x] Preserve/remove/rewrite inventory created.
- [x] Public file map reviewed after scrub.

## Sensitive Content

- [x] Sensitive scan list created.
- [x] Sensitive-string scan run after scrub.
- [x] High-risk file review completed.
- [x] No blocked terms remain in public snapshot outside `docs/sensitive-scan-list.md`.

## Public Docs

- [x] README rewritten for public portfolio review.
- [x] Case-study Markdown created.
- [x] Architecture doc created.
- [x] Product decisions doc created.
- [x] Security and privacy doc created.
- [x] Operational lessons doc created.
- [x] PDF case-study placement/link resolved.

## Demo And Tests

- [x] Synthetic sample docs added.
- [x] Credential-free demo path added.
- [x] Browser query UI added for local demo mode.
- [x] Tests modernized for public architecture.
- [x] Local checks pass without external credentials via `python tests/run_local_checks.py`.
- [x] Demo smoke test completed.

## Release Decision

- [ ] Owner manual review completed.
- [x] Known limitations documented.
- [ ] Publication approved by owner.

## Verification Notes

- Sensitive scan run against public files, excluding `docs/sensitive-scan-list.md` because it intentionally records blocked terms.
- Demo smoke command passed: `python -m src.demo_app.cli "How does the system keep answers grounded?"`.
- Browser demo can be launched with `python -m uvicorn app:app --reload` and queried at `http://127.0.0.1:8000`.
- Demo-quality pass restored the production-derived search workflow shape with filters, RAG/Explain/Wisdom modes, summary panels, scores, and result cards over a richer synthetic enterprise corpus.
- Stdlib local checks passed: `python tests/run_local_checks.py`.
- `python -m pytest` could not be run in this shell because the active Python interpreter did not expose `pytest`, despite dependency installation reporting it available in a different user-site context.
- The approved PDF case study is attached at `case-study/enterprise-document-intelligence-rag-system-v1.0.pdf`.
- PDF scan has owner-approved exceptions for author identity and named-client case-study context.
- Owner manual review and publication approval are still required.
- The clean file snapshot does not include the private source `.git` directory. A final public repository still needs to be initialized or created from that snapshot after owner approval.
