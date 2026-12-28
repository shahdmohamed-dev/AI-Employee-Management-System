from sqlalchemy.orm import Session
from schemas.project import ProjectCreate
from models import Project


def create_new_project(project: ProjectCreate, db: Session):
    new_project = Project(
        project_name=project.project_name,
        description=project.description,
        status=project.status
    )
    db.add(new_project)
    db.commit()
    db.refresh(new_project)
    return new_project


def get_projects(db: Session):
    return db.query(Project).order_by(Project.project_id).all()


def get_project_by_id(project_id: int, db: Session):
    return db.query(Project).filter(Project.project_id == project_id).first()


def update_project_by_id(project_id: int, project_data: ProjectCreate, db: Session):
    project_in_db = db.query(Project).filter(Project.project_id == project_id).first()
    if not project_in_db:
        return None
    project_in_db.project_name = project_data.project_name
    project_in_db.description = project_data.description
    project_in_db.status = project_data.status
    db.commit()
    db.refresh(project_in_db)
    return project_in_db


def delete_project_by_id(project_id: int, db: Session):
    project_in_db = db.query(Project).filter(Project.project_id == project_id).first()
    if not project_in_db:
        return None
    db.delete(project_in_db)
    db.commit()
    return project_in_db
