from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from schemas.project import ProjectCreate, ProjectResponse
from db.session import get_db
from db.repository.project import (
    create_new_project,
    get_projects,
    get_project_by_id,
    update_project_by_id,
    delete_project_by_id,
)


router = APIRouter()


@router.get("/", response_model=list[ProjectResponse])
def list_projects(db: Session = Depends(get_db)):
    return get_projects(db=db)


@router.get("/{project_id}", response_model=ProjectResponse)
def get_project(project_id: int, db: Session = Depends(get_db)):
    project = get_project_by_id(project_id=project_id, db=db)
    if not project:
        raise HTTPException(status_code=404, detail=f"Project with id {project_id} not found")
    return project


@router.post("/", response_model=ProjectResponse)
def create_project(project: ProjectCreate, db: Session = Depends(get_db)):
    return create_new_project(project=project, db=db)


@router.put("/{project_id}", response_model=ProjectResponse)
def update_project(project_id: int, project: ProjectCreate, db: Session = Depends(get_db)):
    updated = update_project_by_id(project_id=project_id, project_data=project, db=db)
    if not updated:
        raise HTTPException(status_code=404, detail=f"Project with id {project_id} not found")
    return updated


@router.delete("/{project_id}")
def delete_project(project_id: int, db: Session = Depends(get_db)):
    deleted = delete_project_by_id(project_id=project_id, db=db)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Project with id {project_id} not found")
    return {"message": f"Project with id {project_id} deleted successfully"}
