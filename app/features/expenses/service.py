import uuid
from datetime import date
from typing import List, Optional, Dict

from app.features.expenses.models import Expense
from app.features.expenses.repository import ExpenseRepository
from app.features.expenses.exceptions import ExpenseNotFoundError


class ExpenseService:
    def __init__(self, repository: ExpenseRepository):
        self.repository = repository

    # ✅ Create Expense
    async def create_expense(
        self,
        title: str,
        amount: float,
        category: str,
        date_: date,
        description: Optional[str] = None,
    ) -> Expense:

        expense = Expense(
            id=str(uuid.uuid4()),
            title=title,
            amount=amount,
            category=category,
            date=date_,
            description=description,
        )

        return await self.repository.create(expense)

    # ✅ Get All Expenses
    async def list_expenses(
        self,
        category: Optional[str] = None,
        start_date: Optional[date] = None,
        end_date: Optional[date] = None,
    ) -> List[Expense]:

        return await self.repository.get_all(category, start_date, end_date)

    # ✅ Get by ID
    async def get_expense(self, expense_id: str) -> Expense:
        expense = await self.repository.get_by_id(expense_id)

        if not expense:
            raise ExpenseNotFoundError("Expense not found")

        return expense

    # ✅ Delete
    async def delete_expense(self, expense_id: str) -> None:
        expense = await self.repository.get_by_id(expense_id)

        if not expense:
            raise ExpenseNotFoundError("Expense not found")

        await self.repository.delete(expense_id)

    # ⭐ IMPORTANT: Summary Logic
    async def get_summary(self, month: int, year: int) -> Dict:

        expenses = await self.repository.get_all()

        # Filter by month & year
        filtered = [
            e for e in expenses
            if e.date.month == month and e.date.year == year
        ]

        total = sum(e.amount for e in filtered)

        category_breakdown: Dict[str, float] = {}

        for e in filtered:
            category_breakdown[e.category] = (
                category_breakdown.get(e.category, 0) + e.amount
            )

        return {
            "total_spent": total,
            "category_breakdown": category_breakdown,
        }