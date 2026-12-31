"""Turns a brand's message into structured data."""

from fastapi import HTTPException
from pydantic import ValidationError

from app.ai import FakeModel
from app.schemas import BriefOut

MAX_TRIES = 2

PROMPT = """Read this brand brief and reply with JSON only.
Keys: brand (text), budget (whole number in rupees), deliverables (list of text).

Brief:
{text}"""


async def extract_brief(text: str, model: FakeModel) -> BriefOut:
    """Ask the AI model to pull the brand, budget and deliverables out of a brief.

    If its reply can't be used, ask once more before giving up.
    """
    for attempt in range(1, MAX_TRIES + 1):
        reply = await model.complete(PROMPT.format(text=text))
        try:
            return BriefOut.model_validate_json(reply)
        except ValidationError:
            if attempt == MAX_TRIES:
                raise HTTPException(status_code=502, detail="Could not read the brief")
