from typing import List, Optional
from datetime import date
from app.features.expenses.models import Expense
from app.features.expenses.repository import ExpenseRepository


class FakeExpenseRepository(ExpenseRepository):
    def __init__(self):
        self.expenses = []

    async def create(self, expense: Expense) -> Expense:
        self.expenses.append(expense)
        return expense

    async def get_all(self, category=None, start_date=None, end_date=None):
        result = self.expenses

        if category:
            result = [e for e in result if e.category == category]

        if start_date:
            result = [e for e in result if e.date >= start_date]

        if end_date:
            result = [e for e in result if e.date <= end_date]

        return result

    async def get_by_id(self, expense_id: str):
        for e in self.expenses:
            if e.id == expense_id:
                return e
        return None

    async def delete(self, expense_id: str):
        self.expenses = [e for e in self.expenses if e.id != expense_id]