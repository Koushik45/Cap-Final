# Retail Assistant Architecture and Deployment

```mermaid
flowchart LR
    U[Shopper / Analyst] --> SUI[Streamlit UI]
    SUI --> API[FastAPI Gateway]
    API --> ORCH[Assistant Orchestrator]
    ORCH --> VDB[(Chroma Vector DB)]
    ORCH --> RULES[Rule Engine]
    ORCH --> INSIGHTS[Insight Aggregator]
    ORCH --> LLM[Managed LLM Endpoint]
    ORCH --> DATA[(Catalog + FAQ + Interaction Data)]
    API --> LOG[(Usage / Feedback Logs)]
    LOG --> MON[Monitoring Dashboard]
    API --> PROD[Product System APIs (Concept)]
```

## Cloud architecture (reference)
- UI: Container app for Streamlit.
- API: FastAPI on container service or managed app service.
- LLM: Managed endpoint (Azure OpenAI / OpenAI API).
- Vector DB: Managed vector store equivalent or Chroma on persistent volume.
- Storage: Object storage for data snapshots and prompt versions.
- Monitoring: Central log analytics for latency, errors, failed retrievals.

## Security controls
- Secrets in managed secret store, not in source code.
- API authentication (JWT or API key) between UI and backend.
- Prompt and output guardrails: no unsupported product claims.
- PII minimization in interaction logs.
- Network segmentation for API and data layers.

## Cost and latency strategy
- Cache frequent query embeddings and retrieval results.
- Use small model for routine Q&A, larger model only for complex comparison.
- Track p50/p95 latency per endpoint.
- Measure token usage, request count, and failed-search ratio.
- Batch offline indexing; avoid re-embedding unchanged catalog documents.
