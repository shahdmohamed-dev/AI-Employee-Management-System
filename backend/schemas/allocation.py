from pydantic import BaseModel
from datetime import date
from typing import Optional


class AllocationCreate(BaseModel):
    employee_id: int
    project_id: int
    workload_percentage: int
    start_date: date
    end_date: Optional[date] = None


class AllocationResponse(BaseModel):
    employee_id: int
    project_id: int
    workload_percentage: int
    start_date: date
    end_date: Optional[date] = None

    class Config:
        from_attributes = True