"""CLI entrypoint for the driftlens tool."""

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="driftlens",
        description="DriftLens — agent failure pattern mining CLI",
    )
    subparsers = parser.add_subparsers(dest="command")

    # driftlens collect — run trace collector
    subparsers.add_parser("collect", help="Start the trace collector")

    # driftlens detect — run failure detector on stored traces
    subparsers.add_parser("detect", help="Run failure detector on stored traces")

    # driftlens cluster — cluster failure embeddings
    subparsers.add_parser("cluster", help="Cluster failure trace embeddings")

    # driftlens label — label clusters via LLM-as-a-Judge
    subparsers.add_parser("label", help="Label clusters using LLM-as-a-Judge + MAST")

    # driftlens serve — start the Failure Registry API
    subparsers.add_parser("serve", help="Start the Failure Registry API (FastAPI)")

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
