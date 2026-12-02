from pydantic import computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8" , extra="ignore")

    # --- Supabase (Auth + API) ---
    SUPABASE_URL: str
    SUPABASE_ANON_KEY: str
    SUPABASE_SERVICE_ROLE_KEY: str

    # --- Postgres (Alembic + direct DB access) ---
    DATABASE_URL: str

    # --- OpenAI (needed once the LLM / embedding layer is wired up) ---
    OPENAI_API_KEY: str
    OPENAI_EMBEDDING_MODEL: str = "text-embedding-3-small"
    OPENAI_EMBEDDING_DIMENSIONS: int = 1536

    allowed_origins: str = "https://localhost:3000,https://localhost:5173"

    @computed_field
    @property
    def cors_origin(self) -> list[str]:
        return [origin.strip() for origin in self.allowed_origins.split(",") if origin.strip()]

settings = Settings()    