from contextvars import ContextVar
from urllib.parse import urlsplit

from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

from .config import settings

owner = ContextVar[str]("owner")
origins = [settings.public_origin, "http://localhost:8000", "http://127.0.0.1:8000"]
mcp = FastMCP(
    "Twiggy", stateless_http=True, json_response=True,
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=[urlsplit(url).netloc for url in origins],
        allowed_origins=origins,
    ),
)
