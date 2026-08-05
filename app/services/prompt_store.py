from __future__ import annotations

from pathlib import Path
import yaml


class PromptStore:
    def __init__(self, prompt_file: str):
        self.prompt_file = Path(prompt_file)
        self.data = self._load()

    def _load(self) -> dict:
        with self.prompt_file.open("r", encoding="utf-8") as f:
            return yaml.safe_load(f)

    def get(self, key: str) -> str:
        sections = key.split(".")
        value = self.data
        for section in sections:
            value = value[section]
        return value
