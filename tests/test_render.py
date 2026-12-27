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
