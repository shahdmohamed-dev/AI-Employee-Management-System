from sqlalchemy.orm import Session
from schemas.employee import EmployeeCreate
from models import Employee


def create_new_employee(employee: EmployeeCreate, db: Session):
    new_employee = Employee(
        name=employee.name,
        email=employee.email,
        role_id=employee.role_id,
        department_id=employee.department_id
    )
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)
    return new_employee


def get_employees(db: Session):
    return db.query(Employee).order_by(Employee.employee_id).all()


def get_employee_by_id(employee_id: int, db: Session):
    return db.query(Employee).filter(Employee.employee_id == employee_id).first()


def update_employee_by_id(employee_id: int, employee_data: EmployeeCreate, db: Session):
    employee_in_db = db.query(Employee).filter(Employee.employee_id == employee_id).first()
    if not employee_in_db:
        return None
    employee_in_db.name = employee_data.name
    employee_in_db.email = employee_data.email
    employee_in_db.role_id = employee_data.role_id
    employee_in_db.department_id = employee_data.department_id
    db.commit()
    db.refresh(employee_in_db)
    return employee_in_db


def delete_employee_by_id(employee_id: int, db: Session):
    employee_in_db = db.query(Employee).filter(Employee.employee_id == employee_id).first()
    if not employee_in_db:
        return None
    db.delete(employee_in_db)
    db.commit()
    return employee_in_db
