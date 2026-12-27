from sqlalchemy import JSON, Column, Float, MetaData, String, Table, create_engine

from .config import settings

options = {"prepare_threshold": None} if settings.database_url.startswith("postgresql") else {}
engine = create_engine(settings.database_url, pool_pre_ping=True, connect_args=options)
schema = MetaData()


def records(name: str) -> Table:
    return Table(name, schema, Column("id", String, primary_key=True),
                 Column("data", JSON, nullable=False))


restaurants = records("twiggy_restaurants")
dishes = records("twiggy_dishes")
users = records("twiggy_users")
tokens = Table(
    "twiggy_tokens", schema,
    Column("digest", String, primary_key=True),
    Column("owner", String, nullable=False),
    Column("expires", Float, nullable=False),
)
orders = Table(
    "twiggy_orders", schema,
    Column("id", String, primary_key=True),
    Column("owner", String, nullable=False, index=True),
    Column("data", JSON, nullable=False),
)
