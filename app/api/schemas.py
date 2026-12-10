# app/api/schemas.py
from decimal import Decimal
from uuid import UUID
from pydantic import BaseModel, EmailStr


class EmployeeCreateRequest(BaseModel):
    personnel_number: str
    last_name: str
    first_name: str
    middle_name: str | None = None
    email: EmailStr
    salary: Decimal
    department_id: int
    position_id: int


class EmployeeResponse(BaseModel):
    id: UUID
    personnel_number: str
    last_name: str
    first_name: str
    email: str
    salary: Decimal
    department_id: int
    position_id: int