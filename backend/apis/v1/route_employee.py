from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from schemas.employee import EmployeeCreate, EmployeeResponse
from db.session import get_db
from db.repository.employee import (
    create_new_employee,
    get_employees,
    get_employee_by_id,
    update_employee_by_id,
    delete_employee_by_id,
)


router = APIRouter()


@router.get("/", response_model=list[EmployeeResponse])
def list_employees(db: Session = Depends(get_db)):
    return get_employees(db=db)


@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int, db: Session = Depends(get_db)):
    employee = get_employee_by_id(employee_id=employee_id, db=db)
    if not employee:
        raise HTTPException(status_code=404, detail=f"Employee with id {employee_id} not found")
    return employee


@router.post("/", response_model=EmployeeResponse)
def create_employee(employee: EmployeeCreate, db: Session = Depends(get_db)):
    return create_new_employee(employee=employee, db=db)


@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: int, employee: EmployeeCreate, db: Session = Depends(get_db)):
    updated = update_employee_by_id(employee_id=employee_id, employee_data=employee, db=db)
    if not updated:
        raise HTTPException(status_code=404, detail=f"Employee with id {employee_id} not found")
    return updated


@router.delete("/{employee_id}")
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    deleted = delete_employee_by_id(employee_id=employee_id, db=db)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Employee with id {employee_id} not found")
    return {"message": f"Employee with id {employee_id} deleted successfully"}
