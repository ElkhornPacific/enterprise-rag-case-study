# Sensitive Scan List

Use this list before publication and after every major scrub pass. The scan-list file itself is excluded from literal-match failure because it records the blocked terms.

## Block Publication On Match

Client and brand terms:

- `Pilot`
- `Pixel`
- `P&P`
- `pilotandpixel`
- `PPTeam`

Personal-name seed terms:

- `Matt`
- `Alford`

Domain and service-name seed terms:

- `search.pilot`
- `pilotandpixel.com`
- `pnp-onedrive-rag`
- `onedrive-rag-storage`
- `rag-supervisor`

Production host/deploy markers:

- `EC2`
- `systemd`
- `.pem`
- `ssh`
- `sudo systemctl`
- `docker run`

Credential and state markers:

- `CLIENT_SECRET`
- `AWS_SECRET_ACCESS_KEY`
- `AWS_ACCESS_KEY_ID`
- `PINECONE_API_KEY`
- `OPENAI_API_KEY`
- `SESSION_SECRET=`
- `supervisor_state`
- `tokens/`

Tenant/source identifiers:

- `pilot-pixel`
- `_Pilot`
- `ONEDRIVE_USER_EMAIL`
- `SHAREPOINT_SITE_ID=`
- `SHAREPOINT_DRIVE_ID=`

## Allowed Only In Private Planning Notes

The planning docs may describe sensitive categories generically, but should avoid literal blocked terms wherever practical so scans remain simple.

## Review Rules

- Any match outside this scan-list file blocks publication until removed, generalized, or explicitly documented as safe.
- Placeholder variable names are acceptable only when they are generic and do not contain real values.
- Public examples must use fake tenant names such as `demo-tenant` or `research-team`.
