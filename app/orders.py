import time

from sqlalchemy import select

from .db import orders

STAGES = [(0, "PLACED"), (10, "ACCEPTED"), (25, "PREPARING"),
          (50, "OUT_FOR_DELIVERY"), (90, "DELIVERED")]


def status(db, owner, order_id, cancel=False):
    owned = (orders.c.id == order_id) & (orders.c.owner == owner)
    row = db.scalar(select(orders.c.data).where(owned).with_for_update())
    if not row:
        raise ValueError("Order not found")
    elapsed = max(0, time.time() - row["placed"])
    stage = next(name for start, name in reversed(STAGES) if elapsed >= start)
    if row.get("cancelled"):
        stage = "CANCELLED"
    elif cancel:
        if stage not in ("PLACED", "ACCEPTED"):
            raise ValueError("Too late to cancel")
        stage = "CANCELLED"
        db.execute(orders.update().where(owned).values(data={**row, "cancelled": True}))
    return {"order_id": order_id, "status": stage, "total": row["cart"]["total"]}
