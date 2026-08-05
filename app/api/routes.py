from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.models.schemas import (
    AskRequest,
    AskResponse,
    CompareRequest,
    CompareResponse,
    FeedbackRequest,
    GenericResponse,
    InsightRequest,
    InsightResponse,
    RecommendRequest,
    RecommendResponse,
)


def get_router(services) -> APIRouter:
    router = APIRouter()

    @router.post("/ask", response_model=AskResponse)
    def ask(req: AskRequest):
        top_k = req.top_k or services["settings"].top_k_retrieval
        answer, sources, success = services["qa"].ask(req.question, top_k)
        services["logger"].log_event(
            endpoint="ask",
            query=req.question,
            recommendation_ids=None,
            source_ids=[f"{s.source_type}:{s.source_id}" for s in sources],
            success=success,
        )
        return AskResponse(answer=answer, sources=sources)

    @router.post("/compare", response_model=CompareResponse)
    def compare(req: CompareRequest):
        text, products = services["compare"].compare(req.product_ids)
        services["logger"].log_event(
            endpoint="compare",
            query=", ".join(req.product_ids),
            recommendation_ids=None,
            source_ids=[f"product:{p['product_id']}" for p in products],
            success=len(products) >= 2,
        )
        return CompareResponse(comparison=text, compared_products=products)

    @router.post("/recommend", response_model=RecommendResponse)
    def recommend(req: RecommendRequest):
        recs, explanation = services["recommend"].recommend(req.product_id, req.user_query)
        services["logger"].log_event(
            endpoint="recommend",
            query=req.user_query or req.product_id,
            recommendation_ids=[r["product_id"] for r in recs],
            source_ids=[f"rule:{req.product_id}"],
            success=bool(recs),
        )
        return RecommendResponse(recommendations=recs, explanation=explanation)

    @router.post("/insights", response_model=InsightResponse)
    def insights(req: InsightRequest):
        summary, metrics = services["insight"].summarize(req.category, req.product_id)
        services["logger"].log_event(
            endpoint="insights",
            query=f"category={req.category},product={req.product_id}",
            recommendation_ids=None,
            source_ids=["customer_interactions"],
            success=metrics.get("records", 0) > 0,
        )
        return InsightResponse(summary=summary, metrics=metrics)

    @router.post("/feedback", response_model=GenericResponse)
    def feedback(req: FeedbackRequest):
        services["logger"].log_feedback(req.endpoint, req.query, req.helpful, req.notes)
        return GenericResponse(status="ok", message="Feedback saved")

    @router.get("/analytics")
    def analytics():
        return services["logger"].get_analytics()

    @router.get("/health", response_model=GenericResponse)
    def health():
        return GenericResponse(status="ok", message="Retail assistant is running")

    return router
