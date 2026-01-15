from fastapi.testclient import TestClient
from app.main import app

# client = TestClient(app)

def test_task_crud_flow(client):
    # create
    r = client.post("/tasks", json={"title": "first"})
    assert r.status_code == 201
    task = r.json()
    assert task["title"] == "first"
    tid = task["id"]

    # get
    r = client.get(f"/tasks/{tid}")
    assert r.status_code == 200
    assert r.json()["id"] == tid

    # update
    r = client.patch(f"/tasks/{tid}", json={"done": True})
    assert r.status_code == 200
    assert r.json()["done"] is True

    # list
    r = client.get("/tasks")
    assert r.status_code == 200
    assert isinstance(r.json(), list)

    # delete
    r = client.delete(f"/tasks/{tid}")
    assert r.status_code == 204

    # confirm deleted
    r = client.get(f"/tasks/{tid}")
    assert r.status_code == 404
