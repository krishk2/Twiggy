import pytest
from pydantic import ValidationError
from sqlalchemy.engine import make_url
from app.config import Settings

RENDER = dict(render=True, render_external_url="https://stage.onrender.com/",
              supabase_url="https://example.supabase.co",
              supabase_publishable_key="sb_publishable_test",
              groq_api_key="example", database_url="postgres://user:p%40ss@db.example/db")


def test_render():
    settings = Settings(_env_file=None, **RENDER)
    url = make_url(settings.database_url)
    assert settings.public_origin == "https://stage.onrender.com"
    assert url.drivername == "postgresql+psycopg"
    assert url.password == "p@ss"
    assert url.query["sslmode"] == "require"


@pytest.mark.parametrize("bad", [
    {"database_url": "sqlite:///demo.db"}, {"groq_api_key": ""},
    {"database_url": RENDER["database_url"] + "?sslmode=disable"},
    {"supabase_url": ""}, {"render_external_url": "http://localhost:8000"},
])
def test_render_fails_closed(bad):
    with pytest.raises(ValidationError) as error:
        Settings(_env_file=None, **(RENDER | bad))
    assert "p%40ss" not in str(error.value)


def test_pooler_routing():
    host = "aws-0-eu-central-1.pooler.supabase.com"
    config = RENDER | dict(supabase_pooler_host=host,
                           database_url="postgres://postgres:p%40ss@db.example.supabase.co/postgres")
    url = make_url(Settings(_env_file=None, **config).database_url)
    assert (url.host, url.port, url.username) == (host, 5432, "postgres.example")
    assert url.password == "p@ss" and url.query["sslmode"] == "require"
    config["database_url"] = url.render_as_string(hide_password=False)
    assert make_url(Settings(_env_file=None, **config).database_url) == url


def test_reject_foreign_pooler():
    config = RENDER | dict(supabase_pooler_host="pooler.example.org",
                           database_url="postgres://postgres:p@db.example.supabase.co/postgres")
    with pytest.raises(ValidationError, match="Invalid Supabase pooler"):
        Settings(_env_file=None, **config)
