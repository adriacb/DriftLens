"""C2 — Failure Detector.

Multi-label failure classification per trace.

Phase 2a (bootstrap): heuristic rules on outcome fields.
  - tool_misuse: outcome == error on execution span
  - cascading_error: sequence of consecutive failures
  - verification_failure: missing validation span

Phase 2b (200+ traces): LLM-as-a-Judge with MAST ontology.
  - context_loss, hallucinated_action, planning_error, scope_creep

Output: {tool_misuse: bool, context_loss: bool, cascading_error: bool, ...}
"""
