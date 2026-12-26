import pytest


def test_add_task_returns_201(client, auth_headers):
    title, description, priority = "Test", "For testing", 1
    
    r = client.post("/tasks", json={"title": title, "description": description, "priority": priority}, headers=auth_headers)
    assert r.status_code == 201


@pytest.mark.parametrize(
    "payload",
    [
        {"title": "", "description": "Invalid title", "priority": 1},
        {"title": "A" * 101, "description": "Title is too long", "priority": 1},
        {"title": "Invalid priority", "description": "Too low", "priority": 0},
        {"title": "Invalid priority", "description": "Too high", "priority": 6},
    ],
    ids=["empty-title", "long-title", "priority-too-low", "priority-too-high"],
)
def test_add_task_rejects_invalid_payloads(client, auth_headers, payload):
    response = client.post("/tasks", json=payload, headers=auth_headers)

    assert response.status_code == 422
    
def test_add_another_task_returns_201(client, auth_headers):
    title, description, priority = "Test2", "For testing", 5
    
    r = client.post("/tasks", json={"title": title, "description": description, "priority": priority}, headers=auth_headers)
    assert r.status_code == 201
    
def test_same_task_returns_409(client, auth_headers):
    title, description, priority = "Test", "For testing", 1

    payload = {"title": title, "description": description, "priority": priority}
    first = client.post("/tasks", json=payload, headers=auth_headers)
    assert first.status_code == 201

    duplicate = client.post("/tasks", json=payload, headers=auth_headers)
    assert duplicate.status_code == 409
    
def test_sort_priority_asc(client, auth_headers):
    title, description, priority = "Test", "For testing", 1
    
    r = client.post("/tasks", json={"title": title, "description": description, "priority": priority}, headers=auth_headers)
    
    title, description, priority = "Test2", "For testing", 5
    r = client.post("/tasks", json={"title": title, "description": description, "priority": priority}, headers=auth_headers)
    
    r = client.get("/tasks", params={"sort": "priority"}, headers=auth_headers)
    assert r.status_code == 200
    assert [task["priority"] for task in r.json()["items"]] == [1, 5]


def test_patch_task_returns_updated_task(client, auth_headers):
    created = client.post(
        "/tasks",
        json={"title": "Before patch", "description": "Original", "priority": 2},
        headers=auth_headers,
    )
    assert created.status_code == 201
    task_id = created.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"title": "After patch", "done": True},
        headers=auth_headers,
    )

    assert response.status_code == 200
    assert response.json()["title"] == "After patch"
    assert response.json()["done"] is True
    assert response.json()["priority"] == 2


def test_patch_task_returns_404_for_missing_task(client, auth_headers):
    response = client.patch(
        "/tasks/999",
        json={"title": "Missing task", "done": True},
        headers=auth_headers,
    )

    assert response.status_code == 404


def test_put_task_returns_replaced_task(client, auth_headers):
    created = client.post(
        "/tasks",
        json={"title": "Before put", "description": "Original", "priority": 2},
        headers=auth_headers,
    )
    assert created.status_code == 201
    task_id = created.json()["id"]

    response = client.put(
        f"/tasks/{task_id}",
        json={"title": "After put", "description": "Replacement", "priority": 5},
        headers=auth_headers,
    )

    assert response.status_code == 200
    assert response.json()["title"] == "After put"
    assert response.json()["description"] == "Replacement"
    assert response.json()["priority"] == 5


def test_put_task_returns_404_for_missing_task(client, auth_headers):
    response = client.put(
        "/tasks/999",
        json={"title": "Missing task", "description": "Replacement", "priority": 5},
        headers=auth_headers,
    )

    assert response.status_code == 404


def test_delete_task_succeeds(client, auth_headers):
    created = client.post(
        "/tasks",
        json={"title": "Task to delete", "description": "Temporary", "priority": 2},
        headers=auth_headers,
    )
    assert created.status_code == 201

    response = client.delete(f"/tasks/{created.json()['id']}", headers=auth_headers)

    assert response.status_code == 204
    assert response.content == b""


def test_delete_task_returns_404_for_missing_task(client, auth_headers):
    response = client.delete("/tasks/999", headers=auth_headers)

    assert response.status_code == 404


def test_rate_limit_returns_429_after_ten_requests(client, auth_headers):
    responses = [
        client.get("/tasks", headers=auth_headers)
        for _ in range(10)
    ]
    limited = client.get("/tasks", headers=auth_headers)

    assert all(response.status_code == 200 for response in responses)
    assert limited.status_code == 429
    assert limited.json()["detail"] == "Too many requests"


def test_sort_priority_desc(client, auth_headers):
    title, description, priority = "Test", "For testing", 1
    
    r = client.post("/tasks", json={"title": title, "description": description, "priority": priority}, headers=auth_headers)
    
    title, description, priority = "Test2", "For testing", 5
    r = client.post("/tasks", json={"title": title, "description": description, "priority": priority}, headers=auth_headers)
    
    r = client.get("/tasks", params={"sort": "-priority"}, headers=auth_headers)
    assert r.status_code == 200
    assert [task["priority"] for task in r.json()["items"]] == [5, 1]
    
    
