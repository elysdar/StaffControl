from unittest.mock import AsyncMock
from uuid import uuid4
import pytest
from app.domain.events import OrderGeneratedEvent
from app.infrastructure.bus import InMemoryEventBus


class TestInMemoryEventBus:
    @pytest.mark.asyncio
    async def test_publish_notifies_all_subscribers(self):
        bus = InMemoryEventBus()
        handler1 = AsyncMock()
        handler2 = AsyncMock()
        bus.subscribe(OrderGeneratedEvent, handler1)
        bus.subscribe(OrderGeneratedEvent, handler2)

        event = OrderGeneratedEvent(
            order_number="VAC-20261208-abc123",
            employee_id=uuid4(),
            hr_event_id=uuid4(),
            sha256="abc123",
        )

        await bus.publish(event)

        handler1.assert_called_once_with(event)
        handler2.assert_called_once_with(event)

    @pytest.mark.asyncio
    async def test_publish_does_not_notify_unsubscribed_handlers(self):
        bus = InMemoryEventBus()
        handler = AsyncMock()
        event = OrderGeneratedEvent(
            order_number="VAC-20261208-abc123",
            employee_id=uuid4(),
            hr_event_id=uuid4(),
            sha256="abc123",
        )

        await bus.publish(event)

        handler.assert_not_called()