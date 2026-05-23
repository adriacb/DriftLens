"""C1 — Trace Collector.

Captures structured execution spans from the agent framework.
Stores traces in DuckDB (local dev) or ClickHouse (production).

Schema per span: run_id, span_id, parent_span_id, agent_id, step_type,
                 tool_name, input_summary, output_summary, outcome,
                 error_type, error_message, token_count, timestamps, metadata.
"""
