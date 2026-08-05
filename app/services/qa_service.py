from __future__ import annotations

from app.models.schemas import SourceRef


class QAService:
    def __init__(self, vector_store, llm_service, prompt_store):
        self.vector_store = vector_store
        self.llm_service = llm_service
        self.prompt_store = prompt_store

    def ask(self, question: str, top_k: int) -> tuple[str, list[SourceRef], bool]:
        result = self.vector_store.query(question, top_k)
        docs = result.get("documents", [[]])[0]
        metas = result.get("metadatas", [[]])[0]

        if not docs:
            return "No matching product information was found.", [], False

        sources = []
        context_lines = []
        for doc, meta in zip(docs, metas):
            context_lines.append(f"[{meta['source_type']}:{meta['source_id']}] {doc}")
            sources.append(
                SourceRef(
                    source_id=meta["source_id"],
                    source_type=meta["source_type"],
                    title=meta["title"],
                    snippet=doc[:220],
                )
            )

        answer = "Based on the catalog and FAQ, here are the most relevant points:\n" + "\n".join(
            f"- {s.title} ({s.source_type}:{s.source_id})" for s in sources
        )

        if self.llm_service.enabled:
            system_prompt = self.prompt_store.get("v1.ask.system")
            user_prompt = self.prompt_store.get("v1.ask.user").format(
                question=question,
                context="\n".join(context_lines),
            )
            try:
                answer = self.llm_service.chat(system_prompt, user_prompt)
            except Exception:
                # Keep API functional when LLM backend is unavailable.
                pass

        return answer, sources, True
