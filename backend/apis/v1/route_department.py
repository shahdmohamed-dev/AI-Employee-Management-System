from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from schemas.department import DepartmentCreate, DepartmentResponse
from db.session import get_db
from db.repository.department import (
    create_new_department,
    get_departments,
    get_department_by_id,
    update_department_by_id,
    delete_department_by_id,
)


router = APIRouter()


@router.get("/", response_model=list[DepartmentResponse])
def list_departments(db: Session = Depends(get_db)):
    return get_departments(db=db)


@router.get("/{department_id}", response_model=DepartmentResponse)
def get_department(department_id: int, db: Session = Depends(get_db)):
    department = get_department_by_id(department_id=department_id, db=db)
    if not department:
        raise HTTPException(status_code=404, detail=f"Department with id {department_id} not found")
    return department


@router.post("/", response_model=DepartmentResponse)
def create_department(department: DepartmentCreate, db: Session = Depends(get_db)):
    return create_new_department(department=department, db=db)


@router.put("/{department_id}", response_model=DepartmentResponse)
def update_department(department_id: int, department: DepartmentCreate, db: Session = Depends(get_db)):
    updated = update_department_by_id(department_id=department_id, department_data=department, db=db)
    if not updated:
        raise HTTPException(status_code=404, detail=f"Department with id {department_id} not found")
    return updated


@router.delete("/{department_id}")
def delete_department(department_id: int, db: Session = Depends(get_db)):
    deleted = delete_department_by_id(department_id=department_id, db=db)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Department with id {department_id} not found")
    return {"message": f"Department with id {department_id} deleted successfully"}

