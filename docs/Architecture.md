# Architecture

## Overview

The public case-study architecture separates credential-free demo behavior from optional provider-backed adapters.

```text
sample_docs/
    |
    v
rag_core.extractors
    |
    v
rag_core.chunking
    |
    v
rag_core.embeddings.LocalHashEmbeddingModel
    |
    v
rag_core.retrieval.LocalVectorIndex
    |
    v
rag_core.generation.build_grounded_answer
```

## Core Components

- **Extraction:** Reads supported document types and returns normalized text plus source metadata.
- **Chunking:** Splits text into bounded chunks with document and section metadata.
- **Embeddings:** Uses deterministic local embeddings for demo/test mode. Optional provider adapters can be added for managed embedding services.
- **Retrieval:** Uses local vector search for demo/test mode. Optional provider adapters can represent managed vector DBs.
- **Reranking:** Keeps a simple deterministic reranker in demo mode while preserving an adapter boundary for external rerankers.
- **Generation:** Produces source-grounded answers from retrieved chunks. Demo mode uses extractive answer composition.
- **Tenant scoping:** Carries tenant identity in metadata and filters retrieval by tenant.

## Optional Provider Boundary

Provider integrations are optional and should not be required for local tests. Public configuration uses placeholders only.

## Reindex And Replay

The public demo can be fully rebuilt from `sample_docs/`. This keeps demo state reproducible and avoids dependence on private SaaS behavior.

