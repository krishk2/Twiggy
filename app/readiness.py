from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from .db import dishes, engine, restaurants, schema


def check_database():
    """Read-only startup gate. Avoid querying the pool on every health probe."""
    try:
        with engine.connect() as db:
            for table in schema.sorted_tables:
                result = db.execute(select(table).limit(0))
                result.close()
            for table in (restaurants, dishes):
                if db.scalar(select(table.c.id).limit(1)) is None:
                    raise RuntimeError("Missing catalogue data. Check the selected database.")
    except SQLAlchemyError as exc:
        raise RuntimeError(database_failure(exc)) from None


def database_failure(exc):
    original = getattr(exc, "orig", exc)
    message = str(original).lower()
    categories = {
        "network is unreachable": "database network unreachable",
        "could not translate host": "database DNS lookup failed",
        "failed to resolve": "database DNS lookup failed",
        "authentication failed": "database credentials rejected",
        "tenant or user not found": "unknown pooler tenant or role",
        "timeout": "database connection timed out",
        "refused": "database connection refused",
        "permission denied": "insufficient database permissions",
        "does not exist": "missing database or schema object",
    }
    reason = next((label for key, label in categories.items() if key in message),
                  type(original).__name__)
    host = engine.url.host or ""
    endpoint = "direct" if host.startswith("db.") else "pooler" if ".pooler." in host else "other"
    return f"Database startup failed ({endpoint}): {reason}"
