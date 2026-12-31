from app.ai import CUT_OFF_REPLY, GOOD_REPLY, FakeModel, get_model
from app.main import app

BRIEF = {"text": "Hi! Glow Labs here. We can pay 12,000 for 1 reel and 2 stories."}
WRONG_TYPE_REPLY = '{"brand": "Glow Labs", "budget": "twelve thousand", "deliverables": []}'


def use_replies(*replies):
    model = FakeModel(list(replies))
    app.dependency_overrides[get_model] = lambda: model
    return model


def test_a_good_reply_is_returned(client):
    use_replies(GOOD_REPLY)

    response = client.post("/briefs/extract", json=BRIEF)

    assert response.status_code == 200
    assert response.json()["budget"] == 12_000


def test_a_cut_off_reply_is_asked_for_again(client):
    model = use_replies(CUT_OFF_REPLY, GOOD_REPLY)

    response = client.post("/briefs/extract", json=BRIEF)

    assert response.status_code == 200
    assert len(model.prompts) == 2


def test_a_budget_in_words_is_asked_for_again(client):
    model = use_replies(WRONG_TYPE_REPLY, GOOD_REPLY)

    response = client.post("/briefs/extract", json=BRIEF)

    assert response.status_code == 200
    assert len(model.prompts) == 2


def test_two_bad_replies_give_a_clear_error(client):
    model = use_replies(CUT_OFF_REPLY, CUT_OFF_REPLY)

    response = client.post("/briefs/extract", json=BRIEF)

    assert response.status_code == 502
    assert response.json()["detail"] == "Could not read the brief"
    assert len(model.prompts) == 2
