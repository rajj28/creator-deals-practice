def test_creators_are_listed_with_their_brands(client):
    creators = client.get("/creators").json()

    assert [creator["name"] for creator in creators] == ["Meera", "Arjun", "Sana", "Dev", "Isha"]
    assert creators[0]["brands"] == ["Spice Box", "Tawa Kitchen", "Fresh Cart"]


def test_the_list_needs_two_queries_at_most(client, queries):
    client.get("/creators")

    assert len(queries) <= 2, f"The page ran {len(queries)} queries for 5 creators"
