# app/domain/events.py
from abc import ABC
from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import UUID, uuid4


@dataclass(frozen=True)
class DomainEvent(ABC):
    event_id: UUID = field(default_factory=uuid4)
    occurred_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass(frozen=True)
class OrderGeneratedEvent(DomainEvent):
    order_number: str = ""
    employee_id: UUID = field(default_factory=uuid4)
    hr_event_id: UUID = field(default_factory=uuid4)
    sha256: str = ""


@dataclass(frozen=True)
class EmployeeStatusChangedEvent(DomainEvent):
    employee_id: UUID = field(default_factory=uuid4)
    old_status: str = ""
    new_status: str = ""