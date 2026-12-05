# MtaaSignal
### Open Economic Intelligence for Everyone

[![CI](https://github.com/shekidele/MtaaSignal/actions/workflows/ci.yml/badge.svg)](https://github.com/shekidele/MtaaSignal/actions/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.12%2B-blue)](https://www.python.org/) [![MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An open-source, explainable economic-intelligence workbench for macro indicators, commodity prices, market data, financial education and scam awareness.

> MVP is offline-first. Built-in observations are fictional, not live market data.

## Features
- Six agents: Macro, Commodity, Market, Risk, Financial Education and Fraud Sentinel.
- Deterministic calculations and risk controls; LLMs cannot set prices or approve trades.
- Offline mode by default; optional OpenAI-compatible and Ollama models. DeepSeek can use its compatible endpoint.
- Streamlit dashboard and FastAPI endpoints.
- Paper simulation only; no brokerage connection or real-money execution.

## Architecture
```mermaid
flowchart TD
 UI[Streamlit] --> API[FastAPI] --> O[Agent Orchestrator]
 O --> A[Macro / Commodity / Market]
 O --> E[Education / Fraud]
 O --> R[Deterministic Risk Engine]
 O --> L[Optional LLM Router]
 L --> P[OpenAI-compatible API or Ollama]
```

## Quick start
Python 3.12+:
```bash
git clone https://github.com/shekidele/MtaaSignal.git
cd MtaaSignal
python -m venv .venv
# Windows: .venv\\Scripts\\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
streamlit run ui/dashboard.py
```
Dashboard: http://localhost:8501

API in another terminal: `uvicorn api.main:app --reload` (docs at http://localhost:8000/docs).
Docker: `docker compose up --build`.

## Optional models
Offline requires no key. Configure `LLM_PROVIDER=openai` and `OPENAI_API_KEY`, or `LLM_PROVIDER=ollama` with `OLLAMA_BASE_URL` and `OLLAMA_MODEL`. DeepSeek can use its OpenAI-compatible endpoint. Never commit secrets.

## Safety
- Simulation only; no live trading.
- Risk decisions are deterministic and block requests exceeding configured limits.
- Demo data is fictional and labelled.
- Alerts are heuristics, not proof of fraud; analysis is not a prediction.
- MCP and external data connectors are not wired in this MVP. Future tools must be permission-scoped and read-only by default.
- No guaranteed returns. Verify claims against primary sources.

See [Architecture](docs/ARCHITECTURE.md), [Roadmap](docs/ROADMAP.md), [Contributing](CONTRIBUTING.md), and [Security](SECURITY.md).

**Disclaimer:** General information and educational simulations only; not financial, investment, legal or tax advice.
