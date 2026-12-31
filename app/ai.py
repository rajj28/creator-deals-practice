"""A stand-in for an AI model, so you don't need an API key."""

from itertools import cycle

GOOD_REPLY = '{"brand": "Glow Labs", "budget": 12000, "deliverables": ["1 reel", "2 stories"]}'
CUT_OFF_REPLY = '{"brand": "Glow Labs", "budget": 12000, "deliver'


class FakeModel:
    """Returns the replies it was given, in order, then starts again.

    The default replies switch between a good one and one that was cut off,
    which real models also send now and then.
    """

    def __init__(self, replies: list[str] | None = None):
        self.prompts: list[str] = []
        self._replies = cycle(replies or [GOOD_REPLY, CUT_OFF_REPLY])

    async def complete(self, prompt: str) -> str:
        self.prompts.append(prompt)
        return next(self._replies)


_model = FakeModel()


def get_model() -> FakeModel:
    return _model
