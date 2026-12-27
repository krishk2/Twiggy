import re

import jwt
from sqlalchemy.engine import make_url
from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", hide_input_in_errors=True)
    ui_origin: str = ""
    render: bool = False
    render_external_url: str = ""
    database_url: str = "sqlite:///twiggy.db"
    supabase_url: str = ""
    supabase_pooler_host: str = ""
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
        if self.render:
            self.validate_render()
        return self

    def validate_render(self):
        if not self.render_external_url.startswith("https://"):
            raise ValueError("Missing Render HTTPS origin")
        if not self.supabase_url.startswith("https://") or not self.groq_api_key.strip():
            raise ValueError("Configure Supabase and Groq on Render")
        if not self.database_url.startswith("postgresql+psycopg://"):
            raise ValueError("Render requires a PostgreSQL database")
        url = make_url(self.database_url)
        direct = re.fullmatch(r"db\.([a-z0-9]+)\.supabase\.co", url.host or "")
        if direct and self.supabase_pooler_host:
            pooler = self.supabase_pooler_host
            if not re.fullmatch(r"aws-\d+-[a-z0-9-]+\.pooler\.supabase\.com", pooler):
                raise ValueError("Invalid Supabase pooler host")
            if not url.username or url.query.keys() & {"host", "hostaddr", "port", "user"}:
                raise ValueError("Use a single Supabase database endpoint")
            url = url.set(host=pooler, port=5432, username=f"{url.username}.{direct[1]}")
        mode = url.query.get("sslmode", "require")
        if mode not in ("require", "verify-ca", "verify-full"):
            raise ValueError("Render requires PostgreSQL TLS")
        self.database_url = url.update_query_dict({"sslmode": mode}).render_as_string(
            hide_password=False)
        self.public_origin = self.render_external_url.rstrip("/")


settings = Settings()
