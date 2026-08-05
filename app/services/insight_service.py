from __future__ import annotations

import pandas as pd


class InsightService:
    def __init__(self, interactions_df: pd.DataFrame, products_df: pd.DataFrame, llm_service, prompt_store):
        self.interactions_df = interactions_df
        self.products_df = products_df
        self.llm_service = llm_service
        self.prompt_store = prompt_store

    def summarize(self, category: str | None, product_id: str | None) -> tuple[str, dict]:
        df = self.interactions_df.copy()

        if category:
            product_ids = self.products_df[self.products_df["category"] == category]["product_id"].astype(str).tolist()
            df = df[df["product_id"].astype(str).isin(product_ids)]

        if product_id:
            df = df[df["product_id"].astype(str) == str(product_id)]

        if df.empty:
            return "No interactions found for the selected filters.", {"records": 0}

        metrics = {
            "records": int(len(df)),
            "avg_rating": float(round(df["rating_given"].mean(), 2)),
            "avg_session_mins": float(round(df["session_minutes"].mean(), 2)),
            "top_intents": df["intent"].value_counts().head(5).to_dict(),
            "conversion_rate": float(round((df["converted"].sum() / len(df)) * 100, 2)),
        }

        summary = (
            f"Analyzed {metrics['records']} interactions. Conversion rate is {metrics['conversion_rate']}%. "
            f"Average rating is {metrics['avg_rating']} and average session length is {metrics['avg_session_mins']} minutes. "
            f"Top intents: {metrics['top_intents']}."
        )

        if self.llm_service.enabled:
            system_prompt = self.prompt_store.get("v1.insights.system")
            user_prompt = self.prompt_store.get("v1.insights.user").format(metrics=metrics)
            try:
                return self.llm_service.chat(system_prompt, user_prompt), metrics
            except Exception:
                # Use deterministic summary when LLM backend is unavailable.
                pass

        return summary, metrics
