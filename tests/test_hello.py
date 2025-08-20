from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_hello_default() -> None:
    res = client.get("/hello/john")
    assert res.status_code == 200
    assert res.json() == {"message": "hello, john"}


def test_hello_loud() -> None:
    res = client.get("hello/john", params={"shout": True})
    assert res.status_code == 200
    assert res.json() == {"message": "HELLO, JOHN"}
