from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from schemas.employee_skill import EmployeeSkillCreate, EmployeeSkillResponse
from db.session import get_db
from db.repository.employee_skill import (
    create_new_employee_skill,
    get_employee_skills,
    get_employee_skill_by_ids,
    update_employee_skill_by_ids,
    delete_employee_skill_by_ids,
)


router = APIRouter()


@router.get("/", response_model=list[EmployeeSkillResponse])
def list_employee_skills(db: Session = Depends(get_db)):
    return get_employee_skills(db=db)


@router.get("/{employee_id}/{skill_id}", response_model=EmployeeSkillResponse)
def get_employee_skill(employee_id: int, skill_id: int, db: Session = Depends(get_db)):
    employee_skill = get_employee_skill_by_ids(employee_id=employee_id, skill_id=skill_id, db=db)
    if not employee_skill:
        raise HTTPException(status_code=404, detail="Employee-Skill link not found")
    return employee_skill


@router.post("/", response_model=EmployeeSkillResponse)
def create_employee_skill(employee_skill: EmployeeSkillCreate, db: Session = Depends(get_db)):
    return create_new_employee_skill(employee_skill=employee_skill, db=db)


@router.put("/{employee_id}/{skill_id}", response_model=EmployeeSkillResponse)
def update_employee_skill(employee_id: int, skill_id: int, employee_skill: EmployeeSkillCreate, db: Session = Depends(get_db)):
    updated = update_employee_skill_by_ids(employee_id=employee_id, skill_id=skill_id, employee_skill_data=employee_skill, db=db)
    if not updated:
        raise HTTPException(status_code=404, detail="Employee-Skill link not found")
    return updated


@router.delete("/{employee_id}/{skill_id}")
def delete_employee_skill(employee_id: int, skill_id: int, db: Session = Depends(get_db)):
    deleted = delete_employee_skill_by_ids(employee_id=employee_id, skill_id=skill_id, db=db)
    if not deleted:
        raise HTTPException(status_code=404, detail="Employee-Skill link not found")
    return {"message": f"Employee-Skill link for employee {employee_id} / skill {skill_id} deleted successfully"}
