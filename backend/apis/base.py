from fastapi import APIRouter, Depends
from core.oauth import get_current_admin
from apis.v1 import route_user
from apis.v1 import route_login
from apis.v1 import route_recommendation
from apis.v1 import (
    route_user,
    route_department,
    route_role,
    route_employee,
    route_skill,
    route_project,
    route_allocation,
    route_employee_skill,
)

api_router = APIRouter()

api_router.include_router(route_user.router, prefix="/users", tags=["users"])
protected_route_options = {"dependencies": [Depends(get_current_admin)]}

api_router.include_router(route_department.router, prefix="/departments", tags=["departments"], **protected_route_options)
api_router.include_router(route_role.router, prefix="/roles", tags=["roles"], **protected_route_options)
api_router.include_router(route_employee.router, prefix="/employees", tags=["employees"], **protected_route_options)
api_router.include_router(route_skill.router, prefix="/skills", tags=["skills"], **protected_route_options)
api_router.include_router(route_project.router, prefix="/projects", tags=["projects"], **protected_route_options)
api_router.include_router(route_allocation.router, prefix="/allocations", tags=["allocations"], **protected_route_options)
api_router.include_router(route_employee_skill.router, prefix="/employee-skills", tags=["employee-skills"], **protected_route_options)
api_router.include_router(route_login.router, tags=["login"])

api_router.include_router(
    route_recommendation.router,
    prefix="/recommend",
    tags=["recommendations"],
)
