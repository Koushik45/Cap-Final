from __future__ import annotations

import json
from pathlib import Path
import pandas as pd


class DataLoader:
    def __init__(self, data_dir: str | Path = "data"):
        self.data_dir = Path(data_dir)

    def load_products(self) -> pd.DataFrame:
        return pd.read_csv(self.data_dir / "product_catalog.csv")

    def load_faqs(self) -> list[dict]:
        with (self.data_dir / "faq.json").open("r", encoding="utf-8") as f:
            return json.load(f)

    def load_recommendation_rules(self) -> dict:
        with (self.data_dir / "recommendation_rules.json").open("r", encoding="utf-8") as f:
            return json.load(f)

    def load_interactions(self) -> pd.DataFrame:
        return pd.read_csv(self.data_dir / "customer_interactions.csv")
