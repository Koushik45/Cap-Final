from __future__ import annotations

import pandas as pd


class CompareService:
    def __init__(self, products_df: pd.DataFrame, llm_service, prompt_store):
        self.products_df = products_df
        self.llm_service = llm_service
        self.prompt_store = prompt_store

    def compare(self, product_ids: list[str]) -> tuple[str, list[dict]]:
        subset = self.products_df[self.products_df["product_id"].astype(str).isin(product_ids)]
        records = subset.to_dict("records")

        if len(records) < 2:
            return "Need at least two valid product IDs for comparison.", records

        lines = ["Comparison summary:"]
        for row in records:
            lines.append(
                f"- {row['name']}: price ${row['price']}, rating {row['rating']}, brand {row['brand']}, features {row['features']}"
            )
        lines.append("Choose based on budget, feature preference and brand fit.")
        fallback_text = "\n".join(lines)

        if self.llm_service.enabled:
            system_prompt = self.prompt_store.get("v1.compare.system")
            user_prompt = self.prompt_store.get("v1.compare.user").format(products=records)
            try:
                text = self.llm_service.chat(system_prompt, user_prompt)
                return text, records
            except Exception:
                # Fall back to deterministic comparison if LLM call fails.
                pass

        return fallback_text, records
