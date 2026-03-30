from abc import ABC, abstractmethod
from typing import List, Optional
from datetime import date
from app.features.expenses.models import Expense


class ExpenseRepository(ABC):

    @abstractmethod
    async def create(self, expense: Expense) -> Expense:
        pass

    @abstractmethod
    async def get_all(
        self,
        category: Optional[str] = None,
        start_date: Optional[date] = None,
        end_date: Optional[date] = None,
    ) -> List[Expense]:
        pass

    @abstractmethod
    async def get_by_id(self, expense_id: str) -> Optional[Expense]:
        pass

    @abstractmethod
    async def delete(self, expense_id: str) -> None:
        pass