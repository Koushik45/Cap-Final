from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Retail GenAI Assistant"
    app_version: str = "1.0.0"
    openai_api_key: str | None = None
    openai_model: str = "gpt-4o-mini"
    chroma_persist_dir: str = "./chroma_db"
    top_k_retrieval: int = 4
    log_db_path: str = "./logs/assistant_logs.db"
    prompts_file: str = "./prompts/prompts.yaml"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


settings = Settings()
BASE_DIR = Path(__file__).resolve().parents[2]
