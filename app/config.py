import jwt
from pydantic import model_validator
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

    @model_validator(mode="after")
    def validate_auth(self):
        key = self.supabase_publishable_key
        if bool(self.supabase_url) != bool(key):
            raise ValueError("Configure both Supabase URL and public key")
        if key and not key.startswith("sb_publishable_"):
            try:
                role = jwt.decode(key, options={"verify_signature": False}).get("role")
            except jwt.PyJWTError:
                role = None
            if role != "anon":
                raise ValueError("Only publishable or legacy anon keys are allowed")
        if self.database_url.startswith(("postgres://", "postgresql://")):
            self.database_url = self.database_url.replace(
                self.database_url.split(":")[0], "postgresql+psycopg", 1)
        return self


settings = Settings()
