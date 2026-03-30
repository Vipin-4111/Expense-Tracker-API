from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from datetime import date

from app.features.expenses.schemas import (
    ExpenseCreate,
    ExpenseResponse,
    ExpenseSummary,
)
from app.features.expenses.service import ExpenseService
from app.dependencies import get_expense_service
from app.features.expenses.exceptions import ExpenseNotFoundError

router = APIRouter()


# ✅ Create Expense
@router.post("/", response_model=ExpenseResponse)
async def create_expense(
    payload: ExpenseCreate,
    service: ExpenseService = Depends(get_expense_service),
):
    expense = await service.create_expense(
        title=payload.title,
        amount=payload.amount,
        category=payload.category,
        date_=payload.date,
        description=payload.description,
    )
    return expense


# ✅ List Expenses
@router.get("/", response_model=list[ExpenseResponse])
async def list_expenses(
    category: Optional[str] = None,
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    service: ExpenseService = Depends(get_expense_service),
):
    return await service.list_expenses(category, start_date, end_date)


# ⭐ Summary Endpoint (MUST BE BEFORE /{expense_id})
@router.get("/summary", response_model=ExpenseSummary)
async def get_summary(
    month: int,
    year: int,
    service: ExpenseService = Depends(get_expense_service),
):
    return await service.get_summary(month, year)


# ✅ Get by ID
@router.get("/{expense_id}", response_model=ExpenseResponse)
async def get_expense(
    expense_id: str,
    service: ExpenseService = Depends(get_expense_service),
):
    try:
        return await service.get_expense(expense_id)
    except ExpenseNotFoundError:
        raise HTTPException(status_code=404, detail="Expense not found")


# ✅ Delete Expense
@router.delete("/{expense_id}")
async def delete_expense(
    expense_id: str,
    service: ExpenseService = Depends(get_expense_service),
):
    try:
        await service.delete_expense(expense_id)
        return {"message": "Deleted successfully"}
    except ExpenseNotFoundError:
        raise HTTPException(status_code=404, detail="Expense not found")