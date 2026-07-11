# Publication Boundary

This repository is being prepared as a sanitized, production-derived public portfolio case study.

## Source Material

The current working tree is source material for the public artifact. It contains implementation code, tests, docs, and operational residue from a private production-derived project. Source material may be inspected and copied into the public snapshot only after it has been scrubbed.

## Public Artifact

The public artifact is a curated clean-history repository named `enterprise-rag-case-study`.

Target public structure:

- `README.md`
- `case-study/`
- `docs/`
- `src/rag_core/`
- `src/demo_app/`
- `sample_docs/`
- `tests/`
- `.env.example`
- `requirements.txt`
- `requirements-dev.txt`

## Non-Public Material

The original git history is non-public. The public repository must be created from a clean snapshot after scrub gates pass.

The following categories are non-public unless rewritten into neutral, portfolio-safe form:

- Client names, brand assets, domains, and tenant identifiers
- Personal notes and internal planning docs
- Live-service manual test scripts
- Host access, deployment, and production operations notes
- Real bucket names, service names, account names, tokens, and generated state

## Source-To-Public Mapping

- Source extraction/chunking/search/generation modules may be curated into `src/rag_core/`.
- Source FastAPI/UI code may be simplified into `src/demo_app/`.
- Source architecture and migration docs may inform new `docs/` pages, but should not be copied verbatim.
- Synthetic sample documents are the only public demo corpus.

