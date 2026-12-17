from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message" : "Welcome to the Expense Management API"}

@app.get("/health")
def health_check():
    return {"status" : "healthy"}

@app.get("/about")
def about():
    return {"application" : "Expense Management API"}

@app.get("/version")
def version():
    return {"version" : "1.0.0"}