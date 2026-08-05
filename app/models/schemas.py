from typing import Any
from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str = Field(..., min_length=3)
    top_k: int | None = Field(default=None, ge=1, le=10)


class SourceRef(BaseModel):
    source_id: str
    source_type: str
    title: str
    snippet: str


class AskResponse(BaseModel):
    answer: str
    sources: list[SourceRef]


class CompareRequest(BaseModel):
    product_ids: list[str] = Field(..., min_length=2, max_length=4)


class CompareResponse(BaseModel):
    comparison: str
    compared_products: list[dict[str, Any]]


class RecommendRequest(BaseModel):
    product_id: str
    user_query: str | None = None


class RecommendationItem(BaseModel):
    product_id: str
    name: str
    reason: str


class RecommendResponse(BaseModel):
    recommendations: list[RecommendationItem]
    explanation: str


class InsightRequest(BaseModel):
    category: str | None = None
    product_id: str | None = None


class InsightResponse(BaseModel):
    summary: str
    metrics: dict[str, Any]


class FeedbackRequest(BaseModel):
    endpoint: str
    query: str
    helpful: bool
    notes: str | None = None


class GenericResponse(BaseModel):
    status: str
    message: str
