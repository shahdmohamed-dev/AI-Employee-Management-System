from pydantic import BaseModel, EmailStr
from typing import Optional


class EmployeeCreate(BaseModel):
    name: str
    email: EmailStr
    role_id: Optional[int] = None
    department_id: Optional[int] = None


class EmployeeResponse(BaseModel):
    employee_id: int
    name: str
    email: EmailStr
    role_id: Optional[int] = None
    department_id: Optional[int] = None

    class Config:
        from_attributes = True