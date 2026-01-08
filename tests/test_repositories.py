# tests/test_repositories.py
import pytest
from uuid import UUID

@pytest.mark.asyncio
async def test_create_repository(client):
    payload = {"owner": "octocat", "repo": "Hello-World"}
    response = client.post("/repositories/", json=payload)
    assert response.status_code in (201, 409)  # 409 if repo already exists
    if response.status_code == 201:
        data = response.json()
        assert data["name"] == "Hello-World"
        assert data["owner"] == "octocat"
        assert "url" in data

@pytest.mark.asyncio
async def test_get_all_repositories(client):
    response = client.get("/repositories/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    if data:
        assert "name" in data[0]
        assert "owner" in data[0]

@pytest.mark.asyncio
async def test_get_one_repository(client):
    # First get all repos to get a valid repo_id
    all_resp = client.get("/repositories/")
    repos = all_resp.json()
    if not repos:
        pytest.skip("No repository to test get_one")
    repo_id = repos[0]["id"]
    response = client.get(f"/repositories/{repo_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == repo_id

@pytest.mark.asyncio
async def test_update_repository(client):
    # Get a repo first
    all_resp = client.get("/repositories/")
    repos = all_resp.json()
    if not repos:
        pytest.skip("No repository to test update")
    repo_id = repos[0]["id"]
    payload = {"stars": 9999, "forks": 8888}
    response = client.put(f"/repositories/{repo_id}", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["stars"] == 9999
    assert data["forks"] == 8888

@pytest.mark.asyncio
async def test_delete_repository(client):
    # Create a new repo to safely delete
    payload = {"owner": "octocat", "repo": "Hello-World"}
    create_resp = client.post("/repositories/", json=payload)
    if create_resp.status_code == 201:
        repo_id = create_resp.json()["id"]
        delete_resp = client.delete(f"/repositories/{repo_id}")
        assert delete_resp.status_code == 204
    else:
        pytest.skip("Repository already exists, skipping delete test")

    