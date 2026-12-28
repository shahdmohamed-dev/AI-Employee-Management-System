from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from schemas.allocation import AllocationCreate, AllocationResponse
from db.session import get_db
from db.repository.allocation import (
    create_new_allocation,
    get_allocations,
    get_allocation_by_ids,
    update_allocation_by_ids,
    delete_allocation_by_ids,
)


router = APIRouter()


@router.get("/", response_model=list[AllocationResponse])
def list_allocations(db: Session = Depends(get_db)):
    return get_allocations(db=db)


@router.get("/{employee_id}/{project_id}", response_model=AllocationResponse)
def get_allocation(employee_id: int, project_id: int, db: Session = Depends(get_db)):
    allocation = get_allocation_by_ids(employee_id=employee_id, project_id=project_id, db=db)
    if not allocation:
        raise HTTPException(status_code=404, detail="Allocation not found")
    return allocation


@router.post("/", response_model=AllocationResponse)
def create_allocation(allocation: AllocationCreate, db: Session = Depends(get_db)):
    return create_new_allocation(allocation=allocation, db=db)


@router.put("/{employee_id}/{project_id}", response_model=AllocationResponse)
def update_allocation(employee_id: int, project_id: int, allocation: AllocationCreate, db: Session = Depends(get_db)):
    updated = update_allocation_by_ids(employee_id=employee_id, project_id=project_id, allocation_data=allocation, db=db)
    if not updated:
        raise HTTPException(status_code=404, detail="Allocation not found")
    return updated


@router.delete("/{employee_id}/{project_id}")
def delete_allocation(employee_id: int, project_id: int, db: Session = Depends(get_db)):
    deleted = delete_allocation_by_ids(employee_id=employee_id, project_id=project_id, db=db)
    if not deleted:
        raise HTTPException(status_code=404, detail="Allocation not found")
    return {"message": f"Allocation for employee {employee_id} / project {project_id} deleted successfully"}
