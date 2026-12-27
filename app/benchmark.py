import asyncio
import json
from pathlib import Path

from .dataset import read_seed
from .replay import replay


async def main():
    queue = asyncio.Semaphore(3)

    async def run(case):
        async with queue:
            row = await replay(case)
            print(row, flush=True)
            return row

    results = await asyncio.gather(*(run(case) for case in read_seed()[2]))
    Path("evaluation.json").write_text(json.dumps(results, indent=2), encoding="utf8")


if __name__ == "__main__":
    asyncio.run(main())
