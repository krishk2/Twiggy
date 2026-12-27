import os
from tempfile import TemporaryDirectory

import httpx
import pytest

scratch = TemporaryDirectory(ignore_cleanup_errors=True)
os.environ["DATABASE_URL"] = "sqlite:///" + scratch.name + "/accounts.db"

from app.db import engine
from app.seed import seed
from app.client import connect
from app.config import settings


@pytest.fixture(scope="session", autouse=True)
def accounts():
    if engine.dialect.name != "sqlite" or engine.url.database != scratch.name + "/accounts.db":
        raise RuntimeError("Tests require a disposable account database")
    seed()
    yield
    engine.dispose()
    scratch.cleanup()


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.fixture
def api():
    with httpx.Client(base_url=settings.mcp_url.removesuffix("/mcp"), timeout=30, trust_env=False) as http:
        yield http


@pytest.fixture
def customer(api):
    def create(**overrides):
        profile = {"diet": "veg", "city": "Bengaluru", "allergens": ["peanut"]}
        response = api.post("/api/eval/token", json=profile | overrides)
        response.raise_for_status()
        return connect("Bearer " + response.json()["token"])
    return create
