from sqlalchemy.orm import Session
from schemas.allocation import AllocationCreate
from models import Allocation


def create_new_allocation(allocation: AllocationCreate, db: Session):
    new_allocation = Allocation(
        employee_id=allocation.employee_id,
        project_id=allocation.project_id,
        workload_percentage=allocation.workload_percentage,
        start_date=allocation.start_date,
        end_date=allocation.end_date
    )
    db.add(new_allocation)
    db.commit()
    db.refresh(new_allocation)
    return new_allocation


def get_allocations(db: Session):
    return db.query(Allocation).order_by(
        Allocation.employee_id, Allocation.project_id
    ).all()


def get_allocation_by_ids(employee_id: int, project_id: int, db: Session):
    return db.query(Allocation).filter(
        Allocation.employee_id == employee_id,
        Allocation.project_id == project_id
    ).first()


def update_allocation_by_ids(employee_id: int, project_id: int, allocation_data: AllocationCreate, db: Session):
    allocation_in_db = db.query(Allocation).filter(
        Allocation.employee_id == employee_id,
        Allocation.project_id == project_id
    ).first()
    if not allocation_in_db:
        return None
    allocation_in_db.workload_percentage = allocation_data.workload_percentage
    allocation_in_db.start_date = allocation_data.start_date
    allocation_in_db.end_date = allocation_data.end_date
    db.commit()
    db.refresh(allocation_in_db)
    return allocation_in_db


def delete_allocation_by_ids(employee_id: int, project_id: int, db: Session):
    allocation_in_db = db.query(Allocation).filter(
        Allocation.employee_id == employee_id,
        Allocation.project_id == project_id
    ).first()
    if not allocation_in_db:
        return None
    db.delete(allocation_in_db)
    db.commit()
    return allocation_in_db
