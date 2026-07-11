"""Command line entry point for the credential-free local demo."""

from __future__ import annotations

import argparse

from src.rag_core.pipeline import answer_question


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the local Enterprise RAG demo.")
    parser.add_argument("question", help="Question to ask the synthetic demo corpus.")
    parser.add_argument("--tenant-id", default="demo-tenant")
    parser.add_argument("--sample-docs-dir", default="sample_docs")
    args = parser.parse_args()
    print(answer_question(args.question, args.sample_docs_dir, args.tenant_id))


if __name__ == "__main__":
    main()

