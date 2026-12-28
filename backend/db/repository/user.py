from sqlalchemy.orm import Session
from schemas.user import UserCreate
from models import Role, User
from core.hashing import Hasher


def create_new_user(user: UserCreate, db: Session):
    default_role = db.query(Role).filter(Role.role_name == "User").first()
    if default_role is None:
        raise RuntimeError("The default User role has not been seeded")

    new_user = User(
        email=user.email,
        password=Hasher.get_password_hash(user.password),
        is_active=True,
        role_id=default_role.role_id,
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def get_users(db: Session):
    return db.query(User).order_by(User.id).all()


def get_user_by_id(user_id: int, db: Session):
    return db.query(User).filter(User.id == user_id).first()

def get_user_by_email(email: str, db: Session):
    return db.query(User).filter(User.email == email).first()


def update_user_by_id(user_id: int, user_data: UserCreate, db: Session):
    user_in_db = db.query(User).filter(User.id == user_id).first()
    if not user_in_db:
        return None
    user_in_db.email = user_data.email
    user_in_db.password = Hasher.get_password_hash(user_data.password)
    db.commit()
    db.refresh(user_in_db)
    return user_in_db


def delete_user_by_id(user_id: int, db: Session):
    user_in_db = db.query(User).filter(User.id == user_id).first()
    if not user_in_db:
        return None
    db.delete(user_in_db)
    db.commit()
    return user_in_db
