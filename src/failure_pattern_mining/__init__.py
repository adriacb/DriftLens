"""
Failure Pattern Mining Layer.

Automated taxonomy of agent execution failures from production traces.

Components:
    collector  — C1: structured trace ingestion from the agent framework
    detector   — C2: multi-label failure detection (heuristic + LLM-judge)
    embedder   — C3: trace-to-vector conversion for clustering
    clusterer  — C4: UMAP + HDBSCAN clustering of failure embeddings
    labeler    — C5: LLM-as-a-Judge cluster naming with MAST ontology
    registry   — C6: live failure taxonomy with FastAPI
    graph      — causal graph construction and embedding (NetworkX + Node2Vec)
"""

__version__ = "0.1.0"
