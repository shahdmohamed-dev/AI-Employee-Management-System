from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

from schemas.skill import SkillCreate, SkillResponse
from db.session import get_db
from db.repository.skill import (
    create_new_skill,
    get_skills,
    get_skill_by_id,
    update_skill_by_id,
    delete_skill_by_id,
)


router = APIRouter()


@router.get("/", response_model=list[SkillResponse])
def list_skills(db: Session = Depends(get_db)):
    return get_skills(db=db)


@router.get("/{skill_id}", response_model=SkillResponse)
def get_skill(skill_id: int, db: Session = Depends(get_db)):
    skill = get_skill_by_id(skill_id=skill_id, db=db)
    if not skill:
        raise HTTPException(status_code=404, detail=f"Skill with id {skill_id} not found")
    return skill


@router.post("/", response_model=SkillResponse)
def create_skill(skill: SkillCreate, request: Request, db: Session = Depends(get_db)):
    created = create_new_skill(skill=skill, db=db)
    request.app.state.skill_ids = tuple(skill.skill_id for skill in get_skills(db))
    return created


@router.put("/{skill_id}", response_model=SkillResponse)
def update_skill(skill_id: int, skill: SkillCreate, db: Session = Depends(get_db)):
    updated = update_skill_by_id(skill_id=skill_id, skill_data=skill, db=db)
    if not updated:
        raise HTTPException(status_code=404, detail=f"Skill with id {skill_id} not found")
    return updated


@router.delete("/{skill_id}")
def delete_skill(skill_id: int, request: Request, db: Session = Depends(get_db)):
    deleted = delete_skill_by_id(skill_id=skill_id, db=db)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Skill with id {skill_id} not found")
    request.app.state.skill_ids = tuple(skill.skill_id for skill in get_skills(db))
    return {"message": f"Skill with id {skill_id} deleted successfully"}
