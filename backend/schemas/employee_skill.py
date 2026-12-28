from pydantic import BaseModel
from typing import Optional


class EmployeeSkillCreate(BaseModel):
    employee_id: int
    skill_id: int
    proficiency_level: str
    years_experience: Optional[int] = None


class EmployeeSkillResponse(BaseModel):
    employee_id: int
    skill_id: int
    proficiency_level: str
    years_experience: Optional[int] = None

    class Config:
        from_attributes = True