from __future__ import annotations

from fastapi import FastAPI

from app.api.routes import get_router
from app.core.config import settings
from app.services.compare_service import CompareService
from app.services.data_loader import DataLoader
from app.services.insight_service import InsightService
from app.services.llm_service import LLMService
from app.services.logger_service import LoggerService
from app.services.prompt_store import PromptStore
from app.services.qa_service import QAService
from app.services.recommend_service import RecommendService
from app.services.vector_store import CatalogVectorStore


def bootstrap_services() -> dict:
    loader = DataLoader("data")
    products = loader.load_products()
    faqs = loader.load_faqs()
    rules = loader.load_recommendation_rules()
    interactions = loader.load_interactions()

    llm = LLMService(settings.openai_api_key, settings.openai_model)
    prompts = PromptStore(settings.prompts_file)
    vector_store = CatalogVectorStore(settings.chroma_persist_dir)
    vector_store.index_documents(products, faqs)

    return {
        "settings": settings,
        "logger": LoggerService(settings.log_db_path),
        "qa": QAService(vector_store, llm, prompts),
        "compare": CompareService(products, llm, prompts),
        "recommend": RecommendService(products, rules, llm, prompts),
        "insight": InsightService(interactions, products, llm, prompts),
    }


services = bootstrap_services()
app = FastAPI(title=settings.app_name, version=settings.app_version)
app.include_router(get_router(services), prefix="/api/v1", tags=["retail-assistant"])
