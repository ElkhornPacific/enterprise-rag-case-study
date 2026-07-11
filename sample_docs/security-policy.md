# Document Intelligence Security Policy

Public demos must not require real credentials. Example configuration files may include placeholder variables, but they must not contain real account identifiers, hostnames, token files, bucket names, or customer domains. Provider-backed mode is optional and should be clearly separated from local demo mode.

Before publication, the repository must pass a sensitive-string scan and a manual high-risk file review. The public snapshot must not include private git history.

