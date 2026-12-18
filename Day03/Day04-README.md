Path Parameters and Query Parameters

1. Learning Objectives

Today, I learned how to work with path parameters and query parameters in FastAPI.

Topics covered:

Path parameters

Query parameters

Multiple query parameters

Combining path and query parameters

Default values

Automatic type conversion and validation

Testing endpoints using Swagger UI

2. Path Parameters

Path parameters are values passed directly through the URL path. They are generally used to identify a specific resource.

Example URL:

GET /users/15

FastAPI implementation:

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}

Key points:

Defined inside the route using curly braces {}.

Required when accessing that particular route.

FastAPI extracts the value from the URL.

The parameter type can be specified using Python type hints.

3. Query Parameters

Query parameters are values passed after the ? symbol in a URL. They are commonly used for filtering and customizing API responses.

Example URL:

GET /products?category=Electronics

FastAPI implementation:

@app.get("/products")
def get_products(category: str = "All"):
    return {"category": category}

Key points:

Defined as function parameters.

Can have default values.

Usually optional when a default value is provided.

Multiple query parameters are separated using &.

4. Multiple Query Parameters

Multiple query parameters can be passed in a single request.

Example URL:

GET /expenses?category=Travel&year=2024

FastAPI implementation:

@app.get("/expenses")
def filter_expenses(category: str = "All", year: int = 2026):
    return {
        "category": category,
        "year": year
    }

Expected response:

{
    "category": "Travel",
    "year": 2024
}

5. Combining Path and Query Parameters

Path and query parameters can be used together in the same endpoint.

Example URL:

GET /users/15?category=Food&year=2026

FastAPI implementation:

@app.get("/users/{user_id}")
def get_user_expenses(user_id: int, category: str = "All", year: int = 2026):
    return {
        "user_id": user_id,
        "category": category,
        "year": year
    }

Expected response:

{
    "user_id": 15,
    "category": "Food",
    "year": 2026
}

6. Automatic Type Conversion and Validation

FastAPI automatically converts and validates incoming parameters based on their declared Python types.

Examples:

Input

Expected behavior

/users/15

Valid integer path parameter

/users/abc

422 validation error

/expenses?year=2026

Valid integer query parameter

/expenses?year=abc

422 validation error

Important HTTP status codes:

Status Code

Meaning

200

OK – Request successful

404

Not Found

422

Unprocessable Entity – Validation error

7. Testing

All implemented endpoints were tested using FastAPI Swagger UI.

Swagger UI URL:

http://127.0.0.1:8000/docs

Tested:

Path parameter extraction.

Query parameter extraction.

Multiple query parameters.

Default query parameter values.

Combined path and query parameters.

Invalid parameter types and automatic validation.

8. Key Learnings

Path parameters are used to identify specific resources.

Query parameters are used to filter or customize API responses.

Multiple query parameters can be passed using &.

FastAPI supports default values for optional query parameters.

Python type hints enable automatic type conversion and validation.

Invalid parameter values can result in a 422 response.

Path and query parameters can be combined in a single API endpoint.