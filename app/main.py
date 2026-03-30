from fastapi import FastAPI
from app.features.expenses.router import router as expense_router

app = FastAPI(title="ExpenseTrackerAPI")

app.include_router(expense_router, prefix="/expenses", tags=["Expenses"])


@app.get("/")
def root():
    return {"message": "API is running "}