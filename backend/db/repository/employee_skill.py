from sqlalchemy.orm import Session
from schemas.employee_skill import EmployeeSkillCreate
from models import EmployeeSkill


def create_new_employee_skill(employee_skill: EmployeeSkillCreate, db: Session):
    new_employee_skill = EmployeeSkill(
        employee_id=employee_skill.employee_id,
        skill_id=employee_skill.skill_id,
        proficiency_level=employee_skill.proficiency_level,
        years_experience=employee_skill.years_experience
    )
    db.add(new_employee_skill)
    db.commit()
    db.refresh(new_employee_skill)
    return new_employee_skill


def get_employee_skills(db: Session):
    return db.query(EmployeeSkill).order_by(
        EmployeeSkill.employee_id, EmployeeSkill.skill_id
    ).all()


def get_employee_skill_by_ids(employee_id: int, skill_id: int, db: Session):
    return db.query(EmployeeSkill).filter(
        EmployeeSkill.employee_id == employee_id,
        EmployeeSkill.skill_id == skill_id
    ).first()


def update_employee_skill_by_ids(employee_id: int, skill_id: int, employee_skill_data: EmployeeSkillCreate, db: Session):
    employee_skill_in_db = db.query(EmployeeSkill).filter(
        EmployeeSkill.employee_id == employee_id,
        EmployeeSkill.skill_id == skill_id
    ).first()
    if not employee_skill_in_db:
        return None
    employee_skill_in_db.proficiency_level = employee_skill_data.proficiency_level
    employee_skill_in_db.years_experience = employee_skill_data.years_experience
    db.commit()
    db.refresh(employee_skill_in_db)
    return employee_skill_in_db


def delete_employee_skill_by_ids(employee_id: int, skill_id: int, db: Session):
    employee_skill_in_db = db.query(EmployeeSkill).filter(
        EmployeeSkill.employee_id == employee_id,
        EmployeeSkill.skill_id == skill_id
    ).first()
    if not employee_skill_in_db:
        return None
    db.delete(employee_skill_in_db)
    db.commit()
    return employee_skill_in_db
