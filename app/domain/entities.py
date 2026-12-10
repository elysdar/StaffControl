from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from decimal import Decimal
from enum import Enum
from uuid import UUID, uuid4


class EmployeeStatus(str, Enum):
    ACTIVE = "active"
    ON_VACATION = "on_vacation"
    ON_SICK_LEAVE = "on_sick_leave"
    DISMISSED = "dismissed"


class EventTypeCode(str, Enum):
    HIRE = "HIRE"
    TRANSFER = "TRANSFER"
    VACATION = "VACATION"
    SICK_LEAVE = "SICK_LEAVE"
    DISMISSAL = "DISMISSAL"


class EventStatus(str, Enum):
    DRAFT = "DRAFT"
    APPROVED = "APPROVED"
    PROCESSED = "PROCESSED"
    REJECTED = "REJECTED"


@dataclass
class EmployeeDocument:
    doc_type: str
    number: str
    expires_at: date | None = None


@dataclass
class Employee:
    id: UUID
    personnel_number: str
    last_name: str
    first_name: str
    email: str
    salary: Decimal
    department_id: int
    position_id: int
    middle_name: str | None = None
    birth_date: date = field(default_factory=lambda: date(1990, 1, 1))
    phone: str | None = None
    hire_date: date = field(default_factory=lambda: date.today())
    status: EmployeeStatus = EmployeeStatus.ACTIVE
    manager_id: UUID | None = None
    documents: list[EmployeeDocument] = field(default_factory=list)


@dataclass
class HREvent:
    id: UUID
    employee_id: UUID
    event_type_code: EventTypeCode | str
    start_date: date
    end_date: date
    status: EventStatus | str = EventStatus.DRAFT
    order_number: str | None = None
    comment: str | None = None


@dataclass
class DocumentTemplate:
    code: str
    name: str
    file_path: str
    format: str = "docx"
    version: int = 1


@dataclass
class GeneratedDocument:
    event_id: UUID
    template_code: str
    file_name: str
    content: bytes
    sha256: str


@dataclass
class AuditRecord:
    actor: str
    action: str
    entity_type: str
    entity_id: str
    changes: dict = field(default_factory=dict)
    occurred_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class DeliveryResult:
    status: str  # "sent" | "failed"
    detail: str | None = None