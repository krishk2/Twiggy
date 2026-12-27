from starlette.concurrency import run_in_threadpool

from .choices import choose
from .edits import edit
from .meal import remember
from .usual import usual


async def respond(user, message, ai, usage, call):
    text = message.lower().strip().rstrip("!.?")
    if text in {"something nice", "hi", "hello", "food", "kuch accha", ""}:
        return {"reply": "What dish or cuisine would you like?"}
    if answer := await edit(text, call):
        return answer
    limits = await run_in_threadpool(remember, user, text)
    if text == "reset filters":
        return {"reply": "Meal filters cleared. Your profile still applies."}
    if text in {"my usual", "usual", "same again", "wahi chahiye"}:
        dish = await run_in_threadpool(usual, user)
        if dish:
            return {"usual": dish, "reply": f"Have {dish['name']} again for INR {dish['price']}?"}
        return {"reply": "No eligible recent purchases. What would you like?"}
    return await choose(text, limits, ai, usage, call)
