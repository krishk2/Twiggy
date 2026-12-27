from contextlib import asynccontextmanager

from .pools import BorrowedTransport, Clients

active: Clients | None = None


@asynccontextmanager
async def resources():
    global active
    if active is not None:
        raise RuntimeError("HTTP client pools already started")
    clients = Clients()
    active = clients
    try:
        yield
    finally:
        active = None
        await clients.close()


def transport():
    return BorrowedTransport(active.transport) if active else None
