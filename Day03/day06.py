from fastapi import FastAPI
from pydantic import BaseModel, Field
from fastapi import HTTPException
app = FastAPI()

expenses = []

class Expense(BaseModel):
    description: str = Field(min_length=3)
    amount: int = Field(gt=0)
    category: str = Field(min_length=3)
    date: str
    notes: str | None = None

@app.post("/expenses")
def create_expenses(expense: Expense):
    new_expense = expense.model_dump()
    id = len(expenses)+1
    new_expense["id"] = id
    expenses.append(new_expense)
    return new_expense

@app.get("/expenses")
def get_expenses():
    return expenses

@app.get("/expenses/{expense_id}")
def get_id(expense_id: int):
    for expense in expenses:
        if expense["id"] == expense_id:
            return expense
    raise HTTPException(
        status_code=404,
        detail="Expense not found"
    )

class ExpenseUpdate(BaseModel):
    description: str = Field(min_length=3)
    amount: int = Field(gt=0)
    category: str = Field(min_length=3)
    date: str
    notes: str | None = None

@app.put("/expenses/{expense_id}")
def update_expense(expense_id: int, updated_data: ExpenseUpdate):
    for index,expense in enumerate(expenses):
        if expense["id"] == expense_id:
            new_expense = updated_data.model_dump()
            new_expense["id"] = expense["id"]
            expenses[index] = new_expense
            return new_expense
    raise HTTPException(
        status_code=404,
        detail="Expense not found"
    )    

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    for index,expense in enumerate(expenses):
        if expense["id"] == expense_id:
            expenses.pop(index)
            return {"message": "Expense deleted successfully"}