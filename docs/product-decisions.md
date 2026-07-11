# Product Decisions

## Positioning

This repo is a portfolio case study, not a production deployment package. The most important product decision is to optimize for reviewer trust: safe content, clear architecture, runnable demo, and honest boundaries.

## Keep The RAG Mechanics Visible

The repo preserves representative code for ingestion, extraction, chunking, retrieval, source attribution, and answer generation. These are the capabilities a technical reviewer needs to inspect.

## Make The Default Demo Credential-Free

Requiring cloud credentials would make the public repo harder to evaluate. Demo mode therefore uses synthetic docs and deterministic local retrieval. Optional provider adapters remain available for architecture credibility.

## Preserve Product Shape, Not Private Data

The UI is included so reviewers can see the workflow and features of the original RAG product: search, filters, source results, AI modes, summaries, scores, and metadata. The local backend is intentionally a safe simulation. It does not need to reproduce the exact private Pinecone, SharePoint, or LLM behavior to serve the portfolio goal.

## Publish From Clean History

The original project history may contain internal notes or operational details. The public repository must start from a clean snapshot after scrub gates pass.

## Prefer Neutral Naming

The public artifact uses neutral enterprise document intelligence language. Private client names, brands, domains, and tenant identifiers are not part of the public story.
