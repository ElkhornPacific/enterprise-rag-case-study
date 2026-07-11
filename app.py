"""Optional ASGI entry point for the local demo app."""

try:
    from src.demo_app.app import app
except Exception as exc:  # pragma: no cover - only used by ASGI servers
    raise RuntimeError(
        "The demo web app could not be loaded. Use `python -m src.demo_app.cli "
        "\"your question\"` for the credential-free command line demo."
    ) from exc

