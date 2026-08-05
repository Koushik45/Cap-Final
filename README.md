# Retail / E-Commerce Product Recommendation and Customer Insights Assistant

This project delivers a complete GenAI retail assistant demo with:
- RAG-based Product Q&A using catalog and FAQ data
- Product comparison workflow
- Rule-based cross-sell recommendation with LLM tool-calling orchestration
- Customer interaction insight summaries
- Source citations and query/recommendation/source logging
- FastAPI backend and Streamlit frontend

## 1. Project Structure

- app/: FastAPI application and AI services
- streamlit_app/: Streamlit shopping-assistant UI
- data/: Synthetic product catalog, FAQ and interaction datasets
- prompts/: Prompt templates with versioning (v1)
- evaluation/: Evaluation set and script
- docs/: Architecture, Responsible AI checklist, PR evidence template
- logs/: Runtime logs and SQLite analytics database

## 2. Core Features Implemented

1. Product Q&A with source citations
- Endpoint: POST /api/v1/ask
- Retrieves top-k documents from Chroma vector DB
- Returns grounded response with source references

2. Product comparison summary
- Endpoint: POST /api/v1/compare
- Compares 2-4 products by pricing, features, rating and suitability

3. Rule-based related-product recommendation
- Endpoint: POST /api/v1/recommend
- Uses recommendation_rules.json
- LLM tool-calling path executes lookup_related_products tool and returns explanation

4. Customer insight summary
- Endpoint: POST /api/v1/insights
- Summarizes synthetic interaction data by category/product filters

5. Feedback and monitoring
- Endpoint: POST /api/v1/feedback
- Endpoint: GET /api/v1/analytics
- Captures helpful/unhelpful recommendation feedback
- Reports popular queries and failed searches

## 3. Setup and Run

### Prerequisites
- Python 3.11+
- Optional: OPENAI_API_KEY for managed LLM responses

### Local Run

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload --port 8000
```

In another terminal:

```bash
streamlit run streamlit_app/app.py --server.port 8501
```

Open:
- API docs: http://localhost:8000/docs
- Streamlit UI: http://localhost:8501

## 4. Docker Run

```bash
docker build -t retail-assistant .
docker run -p 8000:8000 -p 8501:8501 --env-file .env retail-assistant
```

## 5. Evaluation

Run backend first, then:

```bash
python evaluation/run_eval.py
```

Evaluation set covers QA, comparison and recommendation checks in evaluation/eval_set.json.

## 6. Cloud, Deployment and Security Expectations Coverage

- Cloud architecture and deployment design: docs/architecture.md
- Managed LLM and vector DB approach documented
- Product-system API integration concept included
- Cost/latency monitoring strategy included
- Responsible AI checklist: docs/responsible_ai_checklist.md

## 7. MLOps / LLMOps Expectations Coverage

- Prompt versioning: prompts/prompts.yaml (v1)
- Evaluation dataset: evaluation/eval_set.json
- Feedback capture: /api/v1/feedback + logs table
- Monitoring of popular queries and failed searches: /api/v1/analytics
- Responsible AI policy checklist documented

## 8. API Quick Examples

### Ask

```bash
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"Do electronics include warranty?","top_k":4}'
```

### Compare

```bash
curl -X POST http://localhost:8000/api/v1/compare \
  -H "Content-Type: application/json" \
  -d '{"product_ids":["1001","1002"]}'
```

### Recommend

```bash
curl -X POST http://localhost:8000/api/v1/recommend \
  -H "Content-Type: application/json" \
  -d '{"product_id":"1001","user_query":"I travel frequently"}'
```

### Insights

```bash
curl -X POST http://localhost:8000/api/v1/insights \
  -H "Content-Type: application/json" \
  -d '{"category":"Electronics"}'
```

## 9. Final Presentation Assets

Use:
- docs/architecture.md (diagram and architecture narrative)
- docs/responsible_ai_checklist.md
- docs/pr_evidence_template.md
- Streamlit demo walkthrough
