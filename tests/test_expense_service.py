import pytest
from datetime import date

from app.features.expenses.service import ExpenseService
from tests.fakes.fake_expense_repository import FakeExpenseRepository


@pytest.mark.asyncio
async def test_create_expense():
    repo = FakeExpenseRepository()
    service = ExpenseService(repo)

    expense = await service.create_expense(
        title="Food",
        amount=100,
        category="Food",
        date_=date.today(),
    )

    assert expense.title == "Food"
    assert expense.amount == 100


@pytest.mark.asyncio
async def test_summary():
    repo = FakeExpenseRepository()
    service = ExpenseService(repo)

    await service.create_expense(
        title="Food",
        amount=100,
        category="Food",
        date_=date(2026, 3, 10),
    )

    await service.create_expense(
        title="Transport",
        amount=50,
        category="Transport",
        date_=date(2026, 3, 15),
    )

    summary = await service.get_summary(3, 2026)

    assert summary["total_spent"] == 150
    assert summary["category_breakdown"]["Food"] == 100
    assert summary["category_breakdown"]["Transport"] == 50