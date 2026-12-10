from datetime import date
from decimal import Decimal
from unittest.mock import AsyncMock
from uuid import uuid4
import pytest
from app.domain.entities import Employee, EmployeeStatus, HREvent


@pytest.fixture
def sample_employee() -> Employee:
    return Employee(
        id=uuid4(),
        personnel_number="EMP-001",
        last_name="Иванов",
        first_name="Иван",
        middle_name="Иванович",
        email="ivanov@example.com",
        status=EmployeeStatus.ACTIVE,
        salary=Decimal("50000.00"),
        department_id=1,
        position_id=1,
    )


@pytest.fixture
def sample_hr_event(sample_employee: Employee) -> HREvent:
    return HREvent(
        id=uuid4(),
        employee_id=sample_employee.id,
        event_type_code="VACATION",
        start_date=date(2026, 12, 1),
        end_date=date(2026, 12, 14),
        status="APPROVED",
    )


@pytest.fixture
def mock_uow() -> AsyncMock:
    uow = AsyncMock()
    uow.employees = AsyncMock()
    uow.events = AsyncMock()
    uow.documents = AsyncMock()
    uow.notifications = AsyncMock()
    uow.audit = AsyncMock()
    uow.commit = AsyncMock()
    uow.rollback = AsyncMock()
    return uow