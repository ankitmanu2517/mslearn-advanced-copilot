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


class TestCities:
    """Tests for the /countries/{country} route."""

    def test_cities_spain(self) -> None:
        """
        Test that querying cities for Spain returns a valid,
        non-empty list of city name strings.
        """
        response = client.get("/countries/Spain")
        assert response.status_code == 200
        cities: list = response.json()
        assert isinstance(cities, list)
        assert len(cities) > 0
        assert all(isinstance(city, str) and city for city in cities)