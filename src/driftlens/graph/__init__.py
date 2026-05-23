"""Causal Graph module.

Builds and embeds causal failure graphs from structured traces.

Layers:
  builder    — temporal DAG construction (NetworkX) from parent_span_id
  annotator  — backward tracing to label causal vs. temporal edges
  embedding  — Node2Vec (gensim) for graph-level vectors
  clustering — HDBSCAN on graph embeddings -> propagation pattern taxonomy

Decision: agent-level granularity (not span-level). See ADR: agent-level-over-span-level.
"""
