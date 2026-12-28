from collections import defaultdict

from langchain_core.documents import Document
from sqlalchemy.orm import Session

from models import Department, Employee, EmployeeSkill, Role, Skill


def build_employee_documents(db: Session):
    roles = {
        row.role_id: row.role_name
        for row in db.query(Role).all()
    }

    departments = {
        row.department_id: row.department_name
        for row in db.query(Department).all()
    }

    skills = {
        row.skill_id: row.skill_name
        for row in db.query(Skill).all()
    }

    employee_skills = defaultdict(list)

    for row in db.query(EmployeeSkill).all():
        skill_name = skills.get(row.skill_id, "Unknown skill")
        years = (
            row.years_experience
            if row.years_experience is not None
            else "Not recorded"
        )

        employee_skills[row.employee_id].append(
            f"- {skill_name}; proficiency: {row.proficiency_level}; "
            f"years of experience: {years}"
        )

    documents = []

    for employee in db.query(Employee).order_by(Employee.employee_id).all():
        skill_text = "\n".join(employee_skills[employee.employee_id])

        content = (
            f"Employee ID: {employee.employee_id}\n"
            f"Name: {employee.name}\n"
            f"Role: {roles.get(employee.role_id, 'Not recorded')}\n"
            f"Department: "
            f"{departments.get(employee.department_id, 'Not recorded')}\n"
            f"Skills:\n{skill_text or 'No skills recorded'}"
        )

        documents.append(
            Document(
                page_content=content,
                metadata={
                    "employee_id": employee.employee_id,
                    "source": f"employee:{employee.employee_id}",
                },
            )
        )

    return documents