from sqlalchemy.orm import Session
from app.models import User

def create_user(db: Session, name: str, role: str):
    user = User(name=name, role=role)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_users(db: Session):
    return db.query(User).all()