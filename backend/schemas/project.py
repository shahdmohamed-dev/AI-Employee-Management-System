from pydantic import BaseModel
from typing import Optional


class ProjectCreate(BaseModel):
    project_name: str
    description: Optional[str] = None
    status: str


class ProjectResponse(BaseModel):
    project_id: int
    project_name: str
    description: Optional[str] = None
    status: str

    class Config:
        from_attributes = True