# app/application/commands.py
from dataclasses import dataclass
from typing import Any, Protocol
from uuid import UUID
from app.domain.entities import GeneratedDocument


class ICommand(Protocol):
    async def execute(self, uow: Any) -> Any: ...
    async def undo(self, uow: Any) -> None: ...


@dataclass
class ProcessEventCommand(ICommand):
    event_id: UUID
    actor: str
    event_service: Any

    async def execute(self, uow: Any) -> GeneratedDocument:
        if self.event_id is None:
            raise ValueError("event_id не может быть None")
        return await self.event_service.process_event(self.event_id, self.actor)

    async def undo(self, uow: Any) -> None:
        await uow.events.update_status(self.event_id, "APPROVED")