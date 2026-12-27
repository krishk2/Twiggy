from contextlib import AsyncExitStack

from .client import connect


class Workflow(AsyncExitStack):
    """Own a session for one sequential flow, never across customers."""

    def __init__(self, authorization):
        super().__init__()
        self.authorization = authorization
        self.session = None

    async def call_tool(self, name, arguments):
        if self.session is None:
            self.session = await self.enter_async_context(connect(self.authorization))
        return await self.session.call_tool(name, arguments)
