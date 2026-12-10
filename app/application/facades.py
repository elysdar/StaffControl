# app/application/facades.py
from collections.abc import Callable
from typing import Any
from uuid import uuid4
from app.domain.entities import EventTypeCode, HREvent


class StaffControlFacade:
    def __init__(
        self,
        events: Any,
        employees: Any,
        uow_factory: Callable[[], Any],
    ) -> None:
        self._events = events
        self._employees = employees
        self._uow_factory = uow_factory

    async def hire_employee(self, dto: Any, actor: str) -> dict[str, Any]:
        async with self._uow_factory() as uow:
            emp = await self._employees.create(dto, uow)
            event = HREvent(
                id=uuid4(),
                employee_id=emp.id,
                event_type_code=EventTypeCode.HIRE,
                start_date=getattr(dto, "hire_date", None) or __import__("datetime").date.today(),
                end_date=getattr(dto, "hire_date", None) or __import__("datetime").date.today(),
            )
            await uow.events.add(event)
            doc = await self._events.process(event.id, actor)
            await uow.commit()
            return {"employee": emp, "order": doc}