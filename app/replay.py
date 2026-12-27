import asyncio
import time

import httpx

from .auth import identify
from .config import settings
from .runtime import transport
from .scoring import score
from .selection import select_first
from .turn import turn
from .workflow import Workflow


async def replay(case):
    start = time.perf_counter()
    async with httpx.AsyncClient(base_url=settings.mcp_url.removesuffix("/mcp"),
                                 transport=transport(), timeout=30, trust_env=False) as http:
        response = await http.post("/api/eval/token", json=case["profile"])
        response.raise_for_status()
        auth = "Bearer " + response.json()["token"]
        events = []
        user = await asyncio.to_thread(identify, auth)
        async with Workflow(auth) as workflow:
            await turn(user, case["text"], auth, True, events.append, workflow)
            answer = events[-2]
            passed, violation = score(case, answer)
            reviewed, extra = await select_first(auth, answer, workflow) if passed else (False, 0)
        history = await http.get("/api/orders", headers={"Authorization": auth})
        history.raise_for_status()
        premature = bool(history.json())
        return dict(id=case["id"], success=passed and reviewed and not premature,
                    violation=violation or premature, calls=len(events)-2+extra,
                    seconds=round(time.perf_counter()-start, 2),
                    matches=len(answer.get("matches", [])), **answer["usage"],
                    alternatives=len(answer.get("alternatives", [])))
