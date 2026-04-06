from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas import FinanceCreate
from app.services.finance_service import *
from app.utils.roles import check_role

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/finance")
def create(data: FinanceCreate, role: str, db: Session = Depends(get_db)):
    check_role(role, ["admin"])
    return create_finance(db, data)

@router.get("/finance")
def read(role: str, db: Session = Depends(get_db)):
    check_role(role, ["admin", "analyst", "viewer"])
    return get_finance(db)

@router.put("/finance/{id}")
def update(id: int, data: FinanceCreate, role: str, db: Session = Depends(get_db)):
    check_role(role, ["admin"])
    result = update_finance(db, id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Not found")
    return result

@router.delete("/finance/{id}")
def delete(id: int, role: str, db: Session = Depends(get_db)):
    check_role(role, ["admin"])
    result = delete_finance(db, id)
    if not result:
        raise HTTPException(status_code=404, detail="Not found")
    return {"message": "Deleted"}