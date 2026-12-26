from fastapi.testclient import TestClient
from ai.app import app

client = TestClient(app)

def test_empty_search_is_rejected():
    response = client.get("/search", params={"q": ""})
    assert response.status_code == 422


def test_search_returns_ten_movies():
    response = client.get("/search", params={"q": "cozy rainy day anime"})
    assert response.status_code == 200
    assert len(response.json()) == 10

def test_search_returns_posters():
    response = client.get("/search", params={"q":"old man flies his house away with balloons"})
    assert response.status_code == 200
    first = response.json()[0]
    assert first["title"] == "Up"
    assert first["poster_url"].startswith("https://image.tmdb.org/")
