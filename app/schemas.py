from time import monotonic
from urllib.parse import urlsplit

from mcp import ClientSession, types

from .config import settings

_cached = None


class TwiggySession(ClientSession):
    """Twiggy exposes one fixed, role-independent tool catalogue."""

    async def send_request(self, request, result_type, *args, **kwargs):
        global _cached
        url = settings.mcp_url
        local = urlsplit(url).hostname in {"localhost", "127.0.0.1", "::1"}
        listing = isinstance(request.root, types.ListToolsRequest)
        if not (local and listing and request.root.params is None):
            return await super().send_request(request, result_type, *args, **kwargs)
        if _cached:
            source, until, tools = _cached
            if source == url and monotonic() < until:
                return tools.model_copy(deep=True)
        result = await super().send_request(request, result_type, *args, **kwargs)
        if not result.nextCursor:
            _cached = url, monotonic() + 60, result.model_copy(deep=True)
        return result
