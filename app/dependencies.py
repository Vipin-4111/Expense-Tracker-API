from fastapi import Depends
from app.features.expenses.service import ExpenseService
from app.features.expenses.repository import ExpenseRepository


# ✅ import from tests (temporary for dev)
from tests.fakes.fake_expense_repository import FakeExpenseRepository

# ✅ create ONE shared instance
fake_repo = FakeExpenseRepository()


def get_expense_repository():
    return fake_repo

def get_expense_service(
    repo: ExpenseRepository = Depends(get_expense_repository),
) -> ExpenseService:
    return ExpenseService(repo)