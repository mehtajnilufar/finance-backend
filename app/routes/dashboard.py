from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Finance
from app.utils.roles import check_role

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/dashboard")
def summary(role: str, db: Session = Depends(get_db)):
    check_role(role, ["admin", "analyst"])

    data = db.query(Finance).all()

    income = sum(x.amount for x in data if x.type == "income")
    expense = sum(x.amount for x in data if x.type == "expense")

    return {
        "total_income": income,
        "total_expense": expense,
        "balance": income - expense
    }