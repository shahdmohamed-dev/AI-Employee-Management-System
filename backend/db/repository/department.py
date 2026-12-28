from sqlalchemy.orm import Session
from schemas.department import DepartmentCreate
from models import Department


def create_new_department(department: DepartmentCreate, db: Session):
    new_department = Department(
        department_name=department.department_name
    )
    db.add(new_department)
    db.commit()
    db.refresh(new_department)
    return new_department


def get_departments(db: Session):
    return db.query(Department).order_by(Department.department_id).all()


def get_department_by_id(department_id: int, db: Session):
    return db.query(Department).filter(Department.department_id == department_id).first()


def update_department_by_id(department_id: int, department_data: DepartmentCreate, db: Session):
    department_in_db = db.query(Department).filter(Department.department_id == department_id).first()
    if not department_in_db:
        return None
    department_in_db.department_name = department_data.department_name
    db.commit()
    db.refresh(department_in_db)
    return department_in_db


def delete_department_by_id(department_id: int, db: Session):
    department_in_db = db.query(Department).filter(Department.department_id == department_id).first()
    if not department_in_db:
        return None
    db.delete(department_in_db)
    db.commit()
    return department_in_db
