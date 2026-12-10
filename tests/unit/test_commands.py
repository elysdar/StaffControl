from unittest.mock import AsyncMock, MagicMock
from uuid import uuid4
import pytest
from app.application.commands import ProcessEventCommand


class TestProcessEventCommand:
    @pytest.mark.asyncio
    async def test_execute_delegates_to_event_service(self, mock_uow):
        mock_service = AsyncMock()
        mock_service.process_event.return_value = MagicMock()
        event_id = uuid4()
        command = ProcessEventCommand(event_id=event_id, actor="admin", event_service=mock_service)

        result = await command.execute(mock_uow)

        mock_service.process_event.assert_called_once_with(event_id, "admin")
        assert result is not None

    @pytest.mark.asyncio
    async def test_undo_rolls_back_event_status(self, mock_uow):
        mock_service = AsyncMock()
        event_id = uuid4()
        command = ProcessEventCommand(event_id=event_id, actor="admin", event_service=mock_service)

        await command.undo(mock_uow)

        mock_uow.events.update_status.assert_called_once_with(event_id, "APPROVED")