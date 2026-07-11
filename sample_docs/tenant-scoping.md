# Tenant Scoping

Tenant identity is carried in chunk metadata and applied as a retrieval filter. Queries for one tenant should not return chunks that belong to another tenant. Tests cover this negative case directly.

