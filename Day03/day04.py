from fastapi import FastAPI

app = FastAPI()

"""@app.get("/users/5")
def user_id(user_id: int):
    return {"user_id": "5"}"""

@app.get("/products")
def get_products(category: str="All"):
    return {"category" : category}

@app.get("/expenses")
def filter_expenses(category: str="All", year: int=2026):
    return {"category": category,
        "year": year}

@app.get("/users/{user_id}")
def get_user_expenses(user_id: int, category: str="All", year: int=2026):
    return {"user_id": user_id,
            "category": category,
            "year": year}