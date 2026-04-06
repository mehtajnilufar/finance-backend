from sqlalchemy.orm import Session
from app.models import Finance

def create_finance(db: Session, data):
    obj = Finance(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def get_finance(db: Session):
    return db.query(Finance).all()

def update_finance(db: Session, id: int, data):
    record = db.query(Finance).filter(Finance.id == id).first()
    if record:
        for key, value in data.dict().items():
            setattr(record, key, value)
        db.commit()
    return record

def delete_finance(db: Session, id: int):
    record = db.query(Finance).filter(Finance.id == id).first()
    if record:
        db.delete(record)
        db.commit()
    return record