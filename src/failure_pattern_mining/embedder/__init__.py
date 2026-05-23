"""C3 — Trace Embedder.

Converts traces into vectors for clustering.

Strategy (two-level):
  Span level: concat(step_type, tool_name, error_type, outcome) -> embed -> vector
  Trace level: mean pooling of span vectors -> single trace vector

Models: sentence-transformers/all-mpnet-base-v2 (default), text-embedding-3-small (optional).
"""
