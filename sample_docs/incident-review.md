# Retrieval Incident Review

An internal test found that a stale vector index could return outdated policy excerpts after a document update. The root cause was missing replay verification after ingestion changes. The corrective action was to treat the vector index as derived state and add a rebuild path from source documents.

Detection improved by comparing source document timestamps with indexed chunk metadata. Recovery improved by re-extracting source documents, rebuilding chunks, and replacing the local index.

