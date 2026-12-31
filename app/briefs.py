"""Turns a brand's message into structured data."""

import json

from app.ai import FakeModel
from app.schemas import BriefOut

PROMPT = """Read this brand brief and reply with JSON only.
Keys: brand (text), budget (whole number in rupees), deliverables (list of text).

Brief:
{text}"""


async def extract_brief(text: str, model: FakeModel) -> BriefOut:
    """Ask the AI model to pull the brand, budget and deliverables out of a brief."""
    reply = await model.complete(PROMPT.format(text=text))
    data = json.loads(reply)
    return BriefOut(**data)
