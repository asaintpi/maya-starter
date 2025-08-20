# importing
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

# res.status_code = 200/404/500.. the status codes.
# res.json() = the json object from the GET request.
# res.text = the raw output from the GET request.
# res.headers = the response headers.


def test_whoami() -> None:
    res = client.get("/whoami")
    assert res.status_code == 200
    body = res.json()
    assert body == {"app": "Maya Starter", "version": "0.0.1"}
