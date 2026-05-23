"""C4 — Failure Clusterer.

Groups failed traces by similarity.

Pipeline: embeddings -> UMAP (5D for clustering, 2D for viz) -> HDBSCAN
Thresholds: min_cluster_size=10, min_samples=5 (starting point).
Clusters < 5 traces -> noise, not labeled.
New cluster = centroid at distance > threshold from all existing clusters.
"""
