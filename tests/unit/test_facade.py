from unittest.mock import AsyncMock, MagicMock
import pytest
from app.application.facades import StaffControlFacade


class TestStaffControlFacade:
    @pytest.mark.asyncio
    async def test_hire_employee_calls_steps_in_order(self):
        call_order: list[str] = []
        mock_events = AsyncMock()
        mock_employees = AsyncMock()
        mock_uow = AsyncMock()
        mock_uow.__aenter__ = AsyncMock(return_value=mock_uow)
        mock_uow.__aexit__ = AsyncMock(return_value=None)
        mock_uow_factory = MagicMock(return_value=mock_uow)

        mock_employee = MagicMock()
        mock_document = MagicMock()

        async def _create(dto, uow):
            call_order.append("employees.create")
            return mock_employee

        async def _add_event(event):
            call_order.append("uow.events.add")
            return event

        async def _process(event_id, actor):
            call_order.append("events.process")
            return mock_document

        async def _commit():
            call_order.append("uow.commit")

        mock_employees.create.side_effect = _create
        mock_uow.events.add.side_effect = _add_event
        mock_events.process.side_effect = _process
        mock_uow.commit.side_effect = _commit

        facade = StaffControlFacade(
            events=mock_events,
            employees=mock_employees,
            uow_factory=mock_uow_factory,
        )

        result = await facade.hire_employee(MagicMock(), "admin")

        assert call_order == [
            "employees.create",
            "uow.events.add",
            "events.process",
            "uow.commit",
        ]
        assert result["employee"] == mock_employee
        assert result["order"] == mock_document