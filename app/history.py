from fastapi import APIRouter, Header
from sqlalchemy import select

from .auth import identify
from .db import engine, orders
from .orders import stage_at

router = APIRouter()


@router.get("/api/orders")
def history(authorization: str = Header("")):
    owner = identify(authorization)
    query = select(orders).where(orders.c.owner == owner).order_by(
        orders.c.data["placed"].as_float().desc()).limit(10)
    with engine.begin() as db:
        return [
            {"order_id": row.id, "status": stage_at(row.data),
             "total": row.data["cart"]["total"], "lines": row.data["cart"]["lines"],
             "placed": row.data["placed"]}
            for row in db.execute(query).all()
        ]
