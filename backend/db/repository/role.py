from sqlalchemy.orm import Session
from schemas.role import RoleCreate
from models import Role


def create_new_role(role: RoleCreate, db: Session):
    new_role = Role(
        role_name=role.role_name
    )
    db.add(new_role)
    db.commit()
    db.refresh(new_role)
    return new_role


def get_roles(db: Session):
    return db.query(Role).order_by(Role.role_id).all()


def get_role_by_id(role_id: int, db: Session):
    return db.query(Role).filter(Role.role_id == role_id).first()


def update_role_by_id(role_id: int, role_data: RoleCreate, db: Session):
    role_in_db = db.query(Role).filter(Role.role_id == role_id).first()
    if not role_in_db:
        return None
    role_in_db.role_name = role_data.role_name
    db.commit()
    db.refresh(role_in_db)
    return role_in_db


def delete_role_by_id(role_id: int, db: Session):
    role_in_db = db.query(Role).filter(Role.role_id == role_id).first()
    if not role_in_db:
        return None
    db.delete(role_in_db)
    db.commit()
    return role_in_db
