import asyncio
import json
from pathlib import Path

from .runtime import resources
from .dataset import read_seed
from .replay import replay


async def main():
    queue = asyncio.Semaphore(3)

    async def run(case):
        async with queue:
            row = await replay(case)
            print(row, flush=True)
            return row

    async with resources():
        results = await asyncio.gather(*(run(case) for case in read_seed()[2]))
    Path("evaluation.json").write_text(json.dumps(results, indent=2), encoding="utf8")
    count = len(results)

    def total(key):
        return sum(row.get(key, 0) for row in results)

    print(f"Passed {total('success')}/{count}, violations {total('violation')}")
    print(f"Mean calls {total('calls') / count:.3f}, seconds {total('seconds') / count:.2f}")
    print(f"Fallbacks {total('fallback')}, failed IDs", [r["id"] for r in results if not r["success"]])
    from .config import settings
    if settings.model_id == "openai/gpt-oss-20b":
        cost = (0.17 * total("prompt") + 0.36 * total("completion")) / 1_000_000
        print(f"Estimated USD for reported usage {cost:.6f}")


if __name__ == "__main__":
    asyncio.run(main())
