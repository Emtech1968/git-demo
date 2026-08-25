import pytest
from app import app, todos


@pytest.fixture(autouse=True)
def reset_todos():
    """Reset in-memory store before every test for isolation."""
    todos.clear()
    todos.extend([
        {"id": 1, "title": "Buy groceries", "done": False},
        {"id": 2, "title": "Read AI book", "done": False},
    ])
    import app as app_module
    app_module.next_id = 3
    yield


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


class TestGetTodos:
    def test_returns_200(self, client):
        res = client.get("/todos")
        assert res.status_code == 200

    def test_returns_list(self, client):
        res = client.get("/todos")
        data = res.get_json()
        assert isinstance(data, list)

    def test_returns_seeded_todos(self, client):
        res = client.get("/todos")
        data = res.get_json()
        assert len(data) == 2
        assert data[0]["title"] == "Buy groceries"


class TestCreateTodo:
    def test_returns_201(self, client):
        res = client.post("/todos", json={"title": "Walk the dog"})
        assert res.status_code == 201

    def test_returns_created_todo(self, client):
        res = client.post("/todos", json={"title": "Walk the dog"})
        data = res.get_json()
        assert data["title"] == "Walk the dog"
        assert data["done"] is False
        assert "id" in data

    def test_todo_persists_in_list(self, client):
        client.post("/todos", json={"title": "Walk the dog"})
        res = client.get("/todos")
        titles = [t["title"] for t in res.get_json()]
        assert "Walk the dog" in titles


class TestGetSingleTodo:
    def test_returns_200_for_valid_id(self, client):
        res = client.get("/todos/1")
        assert res.status_code == 200

    def test_returns_404_for_missing_id(self, client):
        res = client.get("/todos/999")
        assert res.status_code == 404


class TestSearchTodos:
    def test_returns_200_with_match(self, client):
        res = client.get("/todos/search?q=groceries")
        assert res.status_code == 200

    def test_returns_matching_todos_case_insensitive(self, client):
        res = client.get("/todos/search?q=BOOK")
        data = res.get_json()
        assert len(data) == 1
        assert data[0]["title"] == "Read AI book"

    def test_returns_empty_list_for_no_match(self, client):
        res = client.get("/todos/search?q=nonexistent")
        assert res.status_code == 200
        assert res.get_json() == []

    def test_returns_400_for_missing_q(self, client):
        res = client.get("/todos/search")
        assert res.status_code == 400
        assert res.get_json() == {"error": "q parameter is required"}
