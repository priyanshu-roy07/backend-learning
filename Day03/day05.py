from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class Expense(BaseModel):
    description: str = Field(min_length=3)
    amount: int = Field(gt=0) 
    category: str = Field(min_length=3) 
    date: str = Field(max_length=100) 
    notes: str | None = None

@app.post("/expenses")
def create_expense(expense: Expense):
    return expense