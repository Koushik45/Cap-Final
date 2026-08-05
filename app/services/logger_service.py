from __future__ import annotations

import json
import sqlite3
from datetime import datetime
from pathlib import Path


class LoggerService:
    def __init__(self, db_path: str):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _init_db(self) -> None:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS assistant_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ts TEXT NOT NULL,
                    endpoint TEXT NOT NULL,
                    query TEXT,
                    recommendation_ids TEXT,
                    source_ids TEXT,
                    success INTEGER NOT NULL,
                    metadata TEXT
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS feedback_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ts TEXT NOT NULL,
                    endpoint TEXT NOT NULL,
                    query TEXT NOT NULL,
                    helpful INTEGER NOT NULL,
                    notes TEXT
                )
                """
            )

    def log_event(
        self,
        endpoint: str,
        query: str,
        recommendation_ids: list[str] | None,
        source_ids: list[str] | None,
        success: bool,
        metadata: dict | None = None,
    ) -> None:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                INSERT INTO assistant_logs(ts, endpoint, query, recommendation_ids, source_ids, success, metadata)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    datetime.utcnow().isoformat(),
                    endpoint,
                    query,
                    json.dumps(recommendation_ids or []),
                    json.dumps(source_ids or []),
                    int(success),
                    json.dumps(metadata or {}),
                ),
            )

    def log_feedback(self, endpoint: str, query: str, helpful: bool, notes: str | None) -> None:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                INSERT INTO feedback_logs(ts, endpoint, query, helpful, notes)
                VALUES (?, ?, ?, ?, ?)
                """,
                (datetime.utcnow().isoformat(), endpoint, query, int(helpful), notes),
            )

    def get_analytics(self) -> dict:
        with sqlite3.connect(self.db_path) as conn:
            popular_queries = conn.execute(
                """
                SELECT query, COUNT(*) as c
                FROM assistant_logs
                WHERE query IS NOT NULL AND query <> ''
                GROUP BY query
                ORDER BY c DESC
                LIMIT 10
                """
            ).fetchall()
            failed_searches = conn.execute(
                """
                SELECT query, COUNT(*) as c
                FROM assistant_logs
                WHERE success = 0
                GROUP BY query
                ORDER BY c DESC
                LIMIT 10
                """
            ).fetchall()
            feedback_stats = conn.execute(
                """
                SELECT helpful, COUNT(*) as c
                FROM feedback_logs
                GROUP BY helpful
                """
            ).fetchall()

        return {
            "popular_queries": [{"query": q, "count": c} for q, c in popular_queries],
            "failed_searches": [{"query": q, "count": c} for q, c in failed_searches],
            "feedback": [{"helpful": bool(h), "count": c} for h, c in feedback_stats],
        }
