from sqlalchemy import delete, insert

from .dataset import read_seed
from .db import dishes, engine, restaurants, schema


def seed():
    places, items, _ = read_seed()
    with engine.begin() as connection:
        schema.create_all(connection)
        if connection.dialect.name == "postgresql":
            for table in schema.sorted_tables:
                connection.exec_driver_sql(
                    f"ALTER TABLE {table.name} ENABLE ROW LEVEL SECURITY"
                )
        for table, rows in ((restaurants, places), (dishes, items)):
            connection.execute(delete(table))
            connection.execute(
                insert(table), [{"id": row["id"], "data": row} for row in rows]
            )
    print(f"Seeded {len(places)} restaurants and {len(items)} dishes")


if __name__ == "__main__":
    seed()
