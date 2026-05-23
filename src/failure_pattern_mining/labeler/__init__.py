"""C5 — Cluster Labeler.

Assigns name, description, and actionable root cause to each cluster.

Process:
  1. Select 3-5 representative traces (closest to centroid)
  2. LLM-as-a-Judge with MAST taxonomy as ontology
  3. Human validation on first iteration (HITL)
  4. Persist to Failure Registry with version

Output schema: cluster_id, name, description, mast_category, mast_mode,
               domain_specific, severity, root_cause_hypothesis, recommended_action.
"""
