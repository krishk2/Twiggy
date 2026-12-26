from contextlib import contextmanager

from sqlalchemy import select

from .db import engine, users
from .profile import Profile


@contextmanager
def account(owner: str, *, write: bool = False):
    with engine.begin() as db:
        if write and db.dialect.name == "sqlite":
            db.exec_driver_sql("BEGIN IMMEDIATE")
        query = select(users.c.data).where(users.c.id == owner)
        state = db.scalar(query.with_for_update() if write else query)
        if state is None:
            raise ValueError("Complete your profile first")
        yield db, Profile(**state["profile"]), state
        if write:
            db.execute(users.update().where(users.c.id == owner).values(data=state))
