# Operational Lessons

## Polling Can Be The Right First Move

Document-library webhooks can reduce latency, but they add subscription lifecycle, retry, missed-event, and replay concerns. A polling or delta-token design is often easier to validate and recover for an early production system.

## Derived Indexes Must Be Rebuildable

Embeddings and vector indexes are derived state. The system should be able to rebuild them from the source corpus and metadata whenever possible.

## Tenant Filters Need Tests

Tenant scoping should not depend on developer memory. Retrieval paths need guardrails and negative tests that prove cross-tenant results are excluded.

## Provider Adapters Should Be Replaceable

Embedding, vector search, reranking, and generation providers can change. Keeping provider-specific logic at the edge reduces exit cost and makes local tests faster.

## Public Portfolio Repos Need Their Own Release Gate

Production-derived code can be credible and risky at the same time. A public release should include a sensitive-content scan, manual review, and clean-history snapshot.

