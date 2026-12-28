from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from schemas.user import UserCreate, UserResponse
from core.oauth import get_current_admin
from db.session import get_db
from db.repository.user import (
    create_new_user,
    get_users,
    get_user_by_id,
    get_user_by_email,
    update_user_by_id,
    delete_user_by_id,
)


router = APIRouter()


@router.get("/", response_model=list[UserResponse])
def list_users(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin),
):
    return get_users(db=db)


@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin),
):
    user = get_user_by_id(user_id=user_id, db=db)
    if not user:
        raise HTTPException(status_code=404, detail=f"User with id {user_id} not found")
    return user


@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    if get_user_by_email(email=user.email, db=db):
        raise HTTPException(status_code=409, detail="Email is already registered")
    return create_new_user(user=user, db=db)


@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    user: UserCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin),
):
    updated = update_user_by_id(user_id=user_id, user_data=user, db=db)
    if not updated:
        raise HTTPException(status_code=404, detail=f"User with id {user_id} not found")
    return updated


@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin),
):
    deleted = delete_user_by_id(user_id=user_id, db=db)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"User with id {user_id} not found")
    return {"message": f"User with id {user_id} deleted successfully"}
