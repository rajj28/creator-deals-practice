def test_only_creators_with_paid_deals_are_listed(client):
    report = client.get("/reports/earnings").json()

    assert {row["name"] for row in report} == {"Sana", "Arjun", "Meera", "Isha"}


def test_each_creator_appears_once(client):
    report = client.get("/reports/earnings").json()

    names = [row["name"] for row in report]
    assert len(names) == len(set(names)), f"Some creators are listed twice: {names}"


def test_totals_add_up_all_paid_deals(client):
    report = client.get("/reports/earnings").json()

    totals = {row["name"]: row["total_paid"] for row in report}
    assert totals == {"Sana": 52_000, "Arjun": 15_000, "Meera": 13_000, "Isha": 2_000}
