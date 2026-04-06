from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    role: str


class FinanceCreate(BaseModel):
    amount: float
    type: str
    category: str
    date: str
    note: str