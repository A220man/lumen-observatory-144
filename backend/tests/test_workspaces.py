import pytest
from uuid import uuid4
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_workspace(client: AsyncClient):
    """Test creating a new workspace."""
    payload = {
        "name": "Production",
        "description": "Production workspace",
        "config": {"region": "us-east-1"},
    }
    response = await client.post("/api/v1/workspaces", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Production"
    assert data["description"] == "Production workspace"
    assert "id" in data
    assert "created_at" in data


@pytest.mark.asyncio
async def test_create_workspace_multiple_different_names(client: AsyncClient):
    """Test creating multiple workspaces with different names."""
    payloads = [
        {"name": "Production", "description": "Production workspace"},
        {"name": "Staging", "description": "Staging workspace"},
        {"name": "Development", "description": "Development workspace"},
    ]
    for payload in payloads:
        response = await client.post("/api/v1/workspaces", json=payload)
        assert response.status_code == 201


@pytest.mark.asyncio
async def test_list_workspaces(client: AsyncClient):
    """Test listing workspaces."""
    # Create a workspace first
    payload = {"name": "Test Warehouse", "description": "Test workspace"}
    await client.post("/api/v1/workspaces", json=payload)

    response = await client.get("/api/v1/workspaces")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] >= 1
    assert len(data["items"]) >= 1
    assert data["items"][0]["name"] == "Test Warehouse"


@pytest.mark.asyncio
async def test_list_workspaces_with_pagination(client: AsyncClient):
    """Test listing workspaces with pagination."""
    # Create multiple workspaces
    for i in range(5):
        payload = {"name": f"Workspace {i}", "description": f"Workspace {i} desc"}
        await client.post("/api/v1/workspaces", json=payload)

    # Test pagination
    response = await client.get("/api/v1/workspaces?page=1&page_size=2")
    assert response.status_code == 200
    data = response.json()
    assert data["page_size"] == 2
    assert len(data["items"]) <= 2


@pytest.mark.asyncio
async def test_list_workspaces_with_name_filter(client: AsyncClient):
    """Test filtering workspaces by name."""
    # Create workspaces with different names
    await client.post("/api/v1/workspaces", json={"name": "Alpha", "description": "Alpha desc"})
    await client.post("/api/v1/workspaces", json={"name": "Beta", "description": "Beta desc"})
    await client.post("/api/v1/workspaces", json={"name": "Gamma", "description": "Gamma desc"})

    # Filter by name
    response = await client.get("/api/v1/workspaces?name=Alpha")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 1
    assert data["items"][0]["name"] == "Alpha"


@pytest.mark.asyncio
async def test_get_workspace_not_found(client: AsyncClient):
    """Test getting non-existent workspace."""
    fake_id = uuid4()
    response = await client.get(f"/api/v1/workspaces/{fake_id}")
    assert response.status_code == 404
