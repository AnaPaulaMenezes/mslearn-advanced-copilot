from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]

def test_cities_spain():
    response = client.get("/countries/Spain/cities")
    assert response.status_code == 200
    expected_cities = ["Seville"] 
    assert sorted(response.json()) == sorted(expected_cities)

def test_cities_nonexistent_country():
    response = client.get("/countries/Narnia/cities")
    assert response.status_code == 200
    assert response.json() == []