"""C6 — Failure Registry.

Stores the live failure taxonomy and serves it as a FastAPI.

API:
  GET  /clusters             -> list of active failure types
  GET  /clusters/{id}        -> cluster detail
  POST /classify             -> given trace_id, return nearest cluster
  GET  /clusters/{id}/traces -> representative traces
  GET  /trends               -> frequency by cluster in time window

Schema: cluster_id, name, description, first_seen, last_seen, frequency,
        severity, mast_mapping, representative_traces, label_version, status.
"""
