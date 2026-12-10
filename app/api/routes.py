from decimal import Decimal
from uuid import UUID, uuid4
from fastapi import APIRouter, HTTPException, Request, status
from pydantic import BaseModel
from app.domain.entities import Employee

router = APIRouter(prefix="/api", tags=["employees"])


class EmployeeCreateRequest(BaseModel):
    personnel_number: str
    last_name: str
    first_name: str
    middle_name: str | None = None
    email: str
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


@router.post("/employees", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
async def create_employee(payload: EmployeeCreateRequest, request: Request) -> EmployeeResponse:
    repo = getattr(request.app.state, "employee_repo", None)
    employee = Employee(
        id=uuid4(),
        personnel_number=payload.personnel_number,
        last_name=payload.last_name,
        first_name=payload.first_name,
        middle_name=payload.middle_name,
        email=payload.email,
        salary=payload.salary,
        department_id=payload.department_id,
        position_id=payload.position_id,
    )
    if repo is not None:
        employee = await repo.upsert(employee)
    return EmployeeResponse(
        id=employee.id,
        personnel_number=employee.personnel_number,
        last_name=employee.last_name,
        first_name=employee.first_name,
        email=employee.email,
        salary=employee.salary,
        department_id=employee.department_id,
        position_id=employee.position_id,
    )


@router.get("/employees/{employee_id}", response_model=EmployeeResponse)
async def get_employee(employee_id: UUID, request: Request) -> EmployeeResponse:
    repo = getattr(request.app.state, "employee_repo", None)
    if repo is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Employee not found")
    employee = await repo.get(employee_id)
    if employee is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Employee not found")
    return EmployeeResponse(
        id=employee.id,
        personnel_number=employee.personnel_number,
        last_name=employee.last_name,
        first_name=employee.first_name,
        email=employee.email,
        salary=employee.salary,
        department_id=employee.department_id,
        position_id=employee.position_id,
    )