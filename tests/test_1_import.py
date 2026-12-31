def brand_payload():
    return {
        "creator_id": 1,
        "brand": {"name": "Glow Labs"},
        "budget": {"amount": 12_000, "currency": "INR"},
        "notes": "One reel and two stories",
    }


def test_a_full_payload_is_saved(client):
    response = client.post("/deals/import", json=brand_payload())

    assert response.status_code == 201
    deal = response.json()
    assert deal["brand"] == "Glow Labs"
    assert deal["amount"] == 12_000
    assert deal["status"] == "pending"


def test_notes_can_be_left_out(client):
    payload = brand_payload()
    del payload["notes"]

    response = client.post("/deals/import", json=payload)

    assert response.status_code == 201
    assert response.json()["notes"] == ""


def test_a_deal_without_a_budget_is_rejected(client):
    payload = brand_payload()
    del payload["budget"]

    response = client.post("/deals/import", json=payload)

    assert response.status_code == 422
