from pathlib import Path

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_DIR = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ROOT_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "AgentsIA"
    backend_host: str = "0.0.0.0"
    backend_port: int = 8000
    secret_key: str = "change-me"
    cors_origins: str = "http://localhost:3000"

    openai_api_key: str | None = None
    anthropic_api_key: str | None = None
    default_llm_model: str = "gpt-4o-mini"

    supabase_url: str | None = None
    supabase_service_role_key: str | None = None

    n8n_webhook_base_url: str = "http://localhost:5678"
    n8n_api_key: str | None = None
    n8n_webhook_secret: str = ""

    agents_dir: Path = ROOT_DIR / "agents"
    prompts_dir: Path = ROOT_DIR / "prompts"
    workflows_dir: Path = ROOT_DIR / "workflows"

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors(cls, v: str | list[str]) -> str:
        if isinstance(v, list):
            return ",".join(v)
        return v

    @property
    def cors_origin_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


settings = Settings()
