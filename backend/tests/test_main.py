import pytest
from httpx import AsyncClient, ASGITransport
import os
import sys

# Set test database before importing app
os.environ["DATABASE_URL"] = "sqlite+aiosqlite:///./test_leave_management.db"

from app.main import app
from app.database import engine, Base

@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"

@pytest.fixture(autouse=True)
async def setup_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Cleanup after tests
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

@pytest.mark.anyio
async def test_read_main():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"message": "Server is running"}

@pytest.mark.anyio
async def test_create_leave_request():
    payload = {
        "student_id": 1,
        "reason": "Test reason",
        "start_date": "2023-12-01",
        "end_date": "2023-12-02"
    }
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/leave-requests/", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["student_id"] == 1
    assert data["status"] == "PENDING_PARENT_APPROVAL"
    assert "id" in data

@pytest.mark.anyio
async def test_get_leave_request():
    # Create one first
    payload = {
        "student_id": 2,
        "reason": "Test reason 2",
        "start_date": "2023-12-05",
        "end_date": "2023-12-06"
    }
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        create_response = await client.post("/leave-requests/", json=payload)
        leave_id = create_response.json()["id"]
        
        # Now get it
        get_response = await client.get(f"/leave-requests/{leave_id}")
    assert get_response.status_code == 200
    assert get_response.json()["id"] == leave_id
