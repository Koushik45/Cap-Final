from __future__ import annotations

import pandas as pd


class RecommendService:
    def __init__(self, products_df: pd.DataFrame, rules: dict, llm_service, prompt_store):
        self.products_df = products_df
        self.rules = rules
        self.llm_service = llm_service
        self.prompt_store = prompt_store

    def _lookup_related_products(self, product_id: str) -> dict:
        mapping = self.rules.get("rules", {}).get(product_id, [])
        items = []
        for rec in mapping:
            product = self.products_df[self.products_df["product_id"].astype(str) == rec["product_id"]]
            if product.empty:
                continue
            row = product.iloc[0].to_dict()
            items.append(
                {
                    "product_id": str(row["product_id"]),
                    "name": row["name"],
                    "reason": rec["reason"],
                }
            )
        return {"recommendations": items}

    def recommend(self, product_id: str, user_query: str | None) -> tuple[list[dict], str]:
        tool_result = self._lookup_related_products(product_id)

        if self.llm_service.enabled:
            tools = [
                {
                    "type": "function",
                    "function": {
                        "name": "lookup_related_products",
                        "description": "Get rule-based related products for cross-sell.",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "product_id": {"type": "string"},
                            },
                            "required": ["product_id"],
                        },
                    },
                }
            ]

            def executor(name: str, args: dict):
                if name == "lookup_related_products":
                    return self._lookup_related_products(args["product_id"])
                return {"recommendations": []}

            system_prompt = self.prompt_store.get("v1.recommend.system")
            user_prompt = self.prompt_store.get("v1.recommend.user").format(
                product_id=product_id,
                user_query=user_query or "",
            )
            try:
                response = self.llm_service.tool_call(system_prompt, user_prompt, tools, executor)
                recommendations = (response.get("tool_result") or {}).get("recommendations", tool_result["recommendations"])
                explanation = response.get("final_text") or "Rule-based recommendations generated."
                return recommendations, explanation
            except Exception:
                # Continue with rule-based recommendations when LLM is unavailable.
                pass

        if not tool_result["recommendations"]:
            return [], "No recommendation rules found for this product."

        explanation = "These recommendations are selected by business cross-sell rules based on common co-purchase patterns."
        return tool_result["recommendations"], explanation
