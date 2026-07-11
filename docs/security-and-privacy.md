# Security And Privacy

## Privacy Boundary

The public repository contains no private customer documents, production token files, real tenant IDs, real bucket names, live domains, hostnames, or client branding.

## Demo Data

Only synthetic sample documents are used for the local demo and tests. Demo data is safe to publish and can be regenerated.

## Credentials

`.env.example` contains placeholders only. Real secrets must never be committed.

## Sensitive Scan Gate

Before publication, run the sensitive-string scan described in `docs/sensitive-scan-list.md`. Any match blocks publication until reviewed and removed or explicitly marked safe.

## Git History

The public repository must be created from a clean snapshot. The private source repository history is not public release material.

