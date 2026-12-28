from datetime import date

from sqlalchemy.orm import Session

from core.recommendation import peak_workload
from models import Allocation, Employee


def get_employee_availability(
    db: Session,
    employee_id: int,
    start_date: date,
    end_date: date,
):
    if end_date < start_date:
        raise ValueError("End date must be on or after start date")

    employee = (
        db.query(Employee)
        .filter(Employee.employee_id == employee_id)
        .first()
    )

    if employee is None:
        raise ValueError("Employee not found")

    allocations = (
        db.query(Allocation)
        .filter(
            Allocation.employee_id == employee_id,
            Allocation.start_date <= end_date,
            (
                Allocation.end_date.is_(None)
                | (Allocation.end_date >= start_date)
            ),
        )
        .all()
    )

    workload = peak_workload(allocations, start_date, end_date)
    available = max(0, min(100, 100 - workload))
    if available == 100:
        status = "Fully available"
    elif available > 0:
        status = "Partially available"
    else:
        status = "No spare capacity across the entire requested period"

    return {
        "employee_id": employee_id,
        "name": employee.name,
        "peak_workload_percentage": workload,
        "available_capacity_percentage": available,
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "availability_status": status,
    }