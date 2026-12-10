from unittest.mock import AsyncMock
from uuid import uuid4
import pytest
from httpx import ASGITransport, AsyncClient
from app.main import app


class TestEmployeeAPI:
    @pytest.mark.asyncio
    async def test_create_employee_returns_201(self):
        mock_repo = AsyncMock()
        mock_repo.upsert.side_effect = lambda emp: emp
        app.state.employee_repo = mock_repo

        transport = ASGITransport(app=app)
        async with AsyncClient(transport=transport, base_url="http://test") as client:
            payload = {
                "personnel_number": "EMP-001",
                "last_name": "Иванов",
                "first_name": "Иван",
                "email": "ivanov@example.com",
                "salary": 50000,
                "department_id": 1,
                "position_id": 1,
            }
            response = await client.post("/api/employees", json=payload)

        assert response.status_code == 201
        assert response.json()["personnel_number"] == "EMP-001"

    @pytest.mark.asyncio
    async def test_get_employee_returns_404_for_nonexistent(self):
        mock_repo = AsyncMock()
        mock_repo.get.return_value = None
        app.state.employee_repo = mock_repo

        transport = ASGITransport(app=app)
        async with AsyncClient(transport=transport, base_url="http://test") as client:
            response = await client.get(f"/api/employees/{uuid4()}")

        assert response.status_code == 404