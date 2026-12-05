# Architecture
Streamlit and FastAPI call shared Python modules. The orchestrator composes agent outputs. Calculations and risk decisions are deterministic; optional LLMs are narrative-only.
| Agent | Purpose | Boundary |
|---|---|---|
| Macro Analyst | Describe supplied indicator series | No causal claims |
| Commodity Analyst | Calculate supplied price changes | No unsupported supply-shock claims |
| Market Analyst | Returns and moving averages | No predictions |
| Risk Officer | Enforce simulation limits | May block paper simulation |
| Financial Educator | Explain concepts simply | Education only |
| Fraud Sentinel | Flag suspicious wording | Not proof of fraud |
MVP data is fictional and in memory; there is no live feed or production database. MCP is not connected yet. Future integrations must be allowlisted, scoped, audited and read-only by default. Treat prompts, external feeds and model output as untrusted.
