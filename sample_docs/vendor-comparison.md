# Retrieval Provider Comparison

The evaluation compared local deterministic retrieval, managed vector databases, and database-native vector search. Local deterministic retrieval is best for portfolio demos because it has no token cost, no network dependency, and deterministic results. Managed vector databases are stronger for production scale and metadata filtering. Database-native vector search can reduce vendor count but may require more tuning.

The recommendation was to keep the demo local by default and document optional adapters separately.

