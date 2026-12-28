from sqlalchemy.orm import Session
from schemas.skill import SkillCreate
from models import Skill


def create_new_skill(skill: SkillCreate, db: Session):
    new_skill = Skill(
        skill_name=skill.skill_name
    )
    db.add(new_skill)
    db.commit()
    db.refresh(new_skill)
    return new_skill


def get_skills(db: Session):
    return db.query(Skill).order_by(Skill.skill_id).all()


def get_skill_by_id(skill_id: int, db: Session):
    return db.query(Skill).filter(Skill.skill_id == skill_id).first()


def update_skill_by_id(skill_id: int, skill_data: SkillCreate, db: Session):
    skill_in_db = db.query(Skill).filter(Skill.skill_id == skill_id).first()
    if not skill_in_db:
        return None
    skill_in_db.skill_name = skill_data.skill_name
    db.commit()
    db.refresh(skill_in_db)
    return skill_in_db


def delete_skill_by_id(skill_id: int, db: Session):
    skill_in_db = db.query(Skill).filter(Skill.skill_id == skill_id).first()
    if not skill_in_db:
        return None
    db.delete(skill_in_db)
    db.commit()
    return skill_in_db
