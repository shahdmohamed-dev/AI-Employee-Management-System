from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, Integer, String, ForeignKey, Date, DateTime, JSON
from sqlalchemy import Boolean
from datetime import datetime, timezone


class Base(DeclarativeBase):
    pass


class Department(Base):
    __tablename__ = "department"

    department_id = Column(Integer, primary_key=True)
    department_name = Column(String(100), nullable=False)


class Role(Base):
    __tablename__ = "role"

    role_id = Column(Integer, primary_key=True)
    role_name = Column(String(100), nullable=False)


class Employee(Base):
    __tablename__ = "employee"

    employee_id = Column(Integer, primary_key=True)
    name = Column(String(150), nullable=False)
    email = Column(String(150), nullable=False)

    role_id = Column(Integer, ForeignKey("role.role_id"))
    department_id = Column(Integer, ForeignKey("department.department_id"))


class Skill(Base):
    __tablename__ = "skill"

    skill_id = Column(Integer, primary_key=True)
    skill_name = Column(String(100), nullable=False)


class Project(Base):
    __tablename__ = "project"

    project_id = Column(Integer, primary_key=True)
    project_name = Column(String(150), nullable=False)
    description = Column(String(255))
    status = Column(String(50), nullable=False)


class ProjectSkill(Base):
    __tablename__ = "project_skill"

    project_id = Column(
        Integer,
        ForeignKey("project.project_id"),
        primary_key=True
    )

    skill_id = Column(
        Integer,
        ForeignKey("skill.skill_id"),
        primary_key=True
    )


class Allocation(Base):
    __tablename__ = "allocation"

    employee_id = Column(
        Integer,
        ForeignKey("employee.employee_id"),
        primary_key=True
    )

    project_id = Column(
        Integer,
        ForeignKey("project.project_id"),
        primary_key=True
    )

    workload_percentage = Column(Integer, nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date)


class EmployeeSkill(Base):
    __tablename__ = "employee_skill"

    employee_id = Column(
        Integer,
        ForeignKey("employee.employee_id"),
        primary_key=True
    )

    skill_id = Column(
        Integer,
        ForeignKey("skill.skill_id"),
        primary_key=True
    )

    proficiency_level = Column(String(50), nullable=False)
    years_experience = Column(Integer)

class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True)
    email = Column(String(150), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    role_id = Column(Integer, ForeignKey("role.role_id"), nullable=False)


class RecommendationLog(Base):
    __tablename__ = "recommendation_log"

    id = Column(Integer, primary_key=True)
    requested_at = Column(DateTime, default=lambda: datetime.now(timezone.utc).replace(tzinfo=None), nullable=False)
    request_data = Column(JSON, nullable=False)
    results = Column(JSON, nullable=False)