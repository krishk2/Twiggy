from contextlib import nullcontext

from groq import AsyncGroq
from pydantic import BaseModel, Field

from . import runtime
from .config import settings


class Filters(BaseModel):
    query: str = ""
    min_spice: int = Field(default=0, ge=0, le=5)
    max_price: int = Field(default=100000, gt=0)
    max_eta: int = Field(default=240, gt=0)


async def interpret(message: str, usage=None) -> Filters:
    if not settings.groq_api_key:
        return Filters(query=message.strip())
    shared = runtime.active.groq if runtime.active else None
    connection = nullcontext(shared) if shared else AsyncGroq(
        api_key=settings.groq_api_key, max_retries=0, timeout=12)
    async with connection as client:
        response = await client.chat.completions.create(
            model=settings.model_id,
            messages=[
                {"role": "system", "content": "Extract search filters as JSON. Use a short dish "
                 "name or empty query. Spicy means min_spice 4. Use inclusive INR and minutes. "
                 f"Schema: {Filters.model_json_schema()}"},
                {"role": "user", "content": message},
            ],
            response_format={"type": "json_object"},
        )
    if usage is not None and response.usage:
        usage.update(prompt=response.usage.prompt_tokens, completion=response.usage.completion_tokens)
    return Filters.model_validate_json(response.choices[0].message.content or "")
