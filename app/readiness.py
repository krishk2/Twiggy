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
    except SQLAlchemyError:
        raise RuntimeError("Cannot read the Twiggy schema. Check DATABASE_URL and migrations.") from None
