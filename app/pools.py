import httpx
from groq import AsyncGroq

from .config import settings


class BorrowedTransport(httpx.AsyncBaseTransport):
    """Route through the application pool, leaving shutdown to its owner."""

    def __init__(self, pool):
        self.pool = pool

    async def handle_async_request(self, request):
        return await self.pool.handle_async_request(request)


class Clients:
    def __init__(self):
        self.transport = httpx.AsyncHTTPTransport(trust_env=False)
        self.auth = httpx.Client(timeout=8)
        self.groq = (AsyncGroq(api_key=settings.groq_api_key, max_retries=0, timeout=12)
                     if settings.groq_api_key else None)

    async def close(self):
        await self.transport.aclose()
        self.auth.close()
        if self.groq:
            await self.groq.close()
