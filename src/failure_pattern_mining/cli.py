"""CLI entrypoint for the fpm tool."""

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="fpm",
        description="Failure Pattern Mining Layer — CLI",
    )
    subparsers = parser.add_subparsers(dest="command")

    # fpm collect — run trace collector
    subparsers.add_parser("collect", help="Start the trace collector")

    # fpm detect — run failure detector on stored traces
    subparsers.add_parser("detect", help="Run failure detector on stored traces")

    # fpm cluster — cluster failure embeddings
    subparsers.add_parser("cluster", help="Cluster failure trace embeddings")

    # fpm label — label clusters via LLM-as-a-Judge
    subparsers.add_parser("label", help="Label clusters using LLM-as-a-Judge + MAST")

    # fpm serve — start the Failure Registry API
    subparsers.add_parser("serve", help="Start the Failure Registry API (FastAPI)")

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
