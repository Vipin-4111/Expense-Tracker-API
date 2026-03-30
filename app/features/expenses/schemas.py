from pydantic import BaseModel, Field
from datetime import date
from typing import Optional


class ExpenseCreate(BaseModel):
    title: str = Field(..., min_length=1)
    amount: float = Field(..., gt=0)
    category: str
    date: date
    description: Optional[str] = None


class ExpenseResponse(BaseModel):
    id: str
    title: str
    amount: float
    category: str
    date: date
    description: Optional[str]

    class Config:
        from_attributes = True


class ExpenseSummary(BaseModel):
    total_spent: float
    category_breakdown: dict[str, float]