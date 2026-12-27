from .client import connect
from .conversation import respond


async def turn(user, message, authorization, ai, emit):
    usage = {}
    try:
        async with connect(authorization) as session:
            async def call(name, **args):
                emit({"tool": name, "arguments": args})
                result = await session.call_tool(name, args)
                if result.isError:
                    raise ValueError("Tool rejected request")
                return result.structuredContent

            result = await respond(user, message, ai, usage, call)
    except Exception:
        result = {"error": True, "reply": "Couldn't complete that request. Check your cart, "
                  "budget and filters, or try again."}
    emit({**result, "usage": usage})
    emit(None)
