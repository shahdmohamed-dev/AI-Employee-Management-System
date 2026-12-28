from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from schemas.role import RoleCreate, RoleResponse
from db.session import get_db
from db.repository.role import (
    create_new_role,
    get_roles,
    get_role_by_id,
    update_role_by_id,
    delete_role_by_id,
)


router = APIRouter()


@router.get("/", response_model=list[RoleResponse])
def list_roles(db: Session = Depends(get_db)):
    return get_roles(db=db)


@router.get("/{role_id}", response_model=RoleResponse)
def get_role(role_id: int, db: Session = Depends(get_db)):
    role = get_role_by_id(role_id=role_id, db=db)
    if not role:
        raise HTTPException(status_code=404, detail=f"Role with id {role_id} not found")
    return role


@router.post("/", response_model=RoleResponse)
def create_role(role: RoleCreate, db: Session = Depends(get_db)):
    return create_new_role(role=role, db=db)


@router.put("/{role_id}", response_model=RoleResponse)
def update_role(role_id: int, role: RoleCreate, db: Session = Depends(get_db)):
    updated = update_role_by_id(role_id=role_id, role_data=role, db=db)
    if not updated:
        raise HTTPException(status_code=404, detail=f"Role with id {role_id} not found")
    return updated


@router.delete("/{role_id}")
def delete_role(role_id: int, db: Session = Depends(get_db)):
    deleted = delete_role_by_id(role_id=role_id, db=db)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Role with id {role_id} not found")
    return {"message": f"Role with id {role_id} deleted successfully"}
