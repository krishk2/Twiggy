from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    database_url: str = "sqlite:///twiggy.db"
    supabase_url: str = ""
    supabase_publishable_key: str = ""
    groq_api_key: str = ""
    model_id: str = "openai/gpt-oss-20b"
    public_origin: str = "http://localhost:8000"
    mcp_url: str = "http://127.0.0.1:8000/mcp"


settings = Settings()
