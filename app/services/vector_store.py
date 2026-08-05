from __future__ import annotations

from collections import Counter
from math import sqrt
from typing import Any
import re
import pandas as pd

try:
    import chromadb
    from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction
except Exception:
    chromadb = None
    SentenceTransformerEmbeddingFunction = None


class CatalogVectorStore:
    def __init__(self, persist_dir: str):
        self.mode = "chroma" if chromadb and SentenceTransformerEmbeddingFunction else "local"
        self.docs: list[str] = []
        self.metas: list[dict[str, str]] = []

        if self.mode == "chroma":
            self.client = chromadb.PersistentClient(path=persist_dir)
            embedding_fn = SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
            self.collection = self.client.get_or_create_collection(
                "retail_catalog",
                embedding_function=embedding_fn,
                metadata={"hnsw:space": "cosine"},
            )

    def index_documents(self, products: pd.DataFrame, faqs: list[dict[str, Any]]) -> None:
        if self.mode == "chroma":
            existing = self.collection.count()
            if existing > 0:
                return
        else:
            if self.docs:
                return

        docs: list[str] = []
        ids: list[str] = []
        metadatas: list[dict] = []

        for row in products.to_dict("records"):
            pid = str(row["product_id"])
            text = (
                f"Product {row['name']} ({pid}). Category: {row['category']}. Price: {row['price']} USD. "
                f"Brand: {row['brand']}. Rating: {row['rating']}. Description: {row['description']}. "
                f"Features: {row['features']}."
            )
            docs.append(text)
            ids.append(f"product:{pid}")
            metadatas.append({
                "source_type": "product",
                "source_id": pid,
                "title": row["name"],
            })

        for item in faqs:
            fid = item["faq_id"]
            docs.append(f"FAQ question: {item['question']} Answer: {item['answer']}")
            ids.append(f"faq:{fid}")
            metadatas.append({
                "source_type": "faq",
                "source_id": fid,
                "title": item["question"],
            })

        if self.mode == "chroma":
            self.collection.add(documents=docs, ids=ids, metadatas=metadatas)
        else:
            self.docs = docs
            self.metas = metadatas

    def _tokenize(self, text: str) -> Counter:
        tokens = re.findall(r"[a-z0-9]+", text.lower())
        return Counter(tokens)

    def _cosine(self, a: Counter, b: Counter) -> float:
        if not a or not b:
            return 0.0
        keys = set(a.keys()) | set(b.keys())
        dot = sum(a[k] * b[k] for k in keys)
        na = sqrt(sum(v * v for v in a.values()))
        nb = sqrt(sum(v * v for v in b.values()))
        if na == 0 or nb == 0:
            return 0.0
        return dot / (na * nb)

    def query(self, question: str, top_k: int = 4) -> dict[str, Any]:
        if self.mode == "chroma":
            return self.collection.query(query_texts=[question], n_results=top_k)

        q = self._tokenize(question)
        scored = []
        for i, doc in enumerate(self.docs):
            score = self._cosine(q, self._tokenize(doc))
            scored.append((score, i))
        scored.sort(reverse=True)
        top = [idx for _, idx in scored[:top_k] if self.docs]
        return {
            "documents": [[self.docs[i] for i in top]],
            "metadatas": [[self.metas[i] for i in top]],
        }
