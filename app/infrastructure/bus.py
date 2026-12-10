from collections.abc import Awaitable, Callable
from typing import Any


class InMemoryEventBus:
    def __init__(self) -> None:
        self._handlers: dict[type[Any], list[Callable[[Any], Awaitable[None]]]] = {}

    def subscribe(self, event_type: type[Any], handler: Callable[[Any], Awaitable[None]]) -> None:
        self._handlers.setdefault(event_type, []).append(handler)

    async def publish(self, event: Any) -> None:
        for handler in list(self._handlers.get(type(event), [])):
            await handler(event)