Request Body and Pydantic Models

1. Learning Objectives

Understand HTTP request bodies.

Understand how JSON data is sent to an API.

Learn how to create Pydantic models using BaseModel.

Validate incoming request data using data types and field constraints.

Understand required, optional, and nullable fields.

Understand FastAPI's automatic request validation and HTTP 422 errors.

2. What is a Request Body?

A request body is the data sent by a client to a server as part of an HTTP request.

It is commonly used with:

POST – Creating resources.

PUT – Replacing resources.

PATCH – Partially updating resources.

For the Expense Management API, a client can send expense details in JSON format.

Example:

{
    "description": "Travel to BALI",
    "amount": 2500,
    "category": "Travel",
    "date": "25/12/2026"
}

3. What is Pydantic?

Pydantic is a Python library used for data validation and parsing.

FastAPI integrates Pydantic to validate incoming request data automatically.

BaseModel

BaseModel is used to define the structure of incoming data, including:

Field names.

Expected data types.

Required and optional fields.

Validation constraints.

4. Implementing a Pydantic Model

Created an Expense model to define the expected structure of an expense request.

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class Expense(BaseModel):
    description: str = Field(min_length=3)
    amount: int = Field(gt=0)
    category: str = Field(min_length=3)
    date: str
    notes: str | None = Field(default=None, max_length=200)

@app.post("/expenses")
def create_expense(expense: Expense):
    return expense

Understanding Field()

Field() is used to add validation constraints to model attributes.

Constraint

Purpose

gt=0

Value must be greater than 0

ge=0

Value must be greater than or equal to 0

min_length=3

Minimum string length is 3

max_length=200

Maximum string length is 200

5. Required, Optional and Nullable Fields

Understanding the difference between required and optional fields is important.

Declaration

Required?

Accepts None?

notes: str

Yes

No

notes: str | None

Yes

Yes

notes: str | None = None

No

Yes

notes: str = "General"

No

No

In the Expense model:

notes: str | None = Field(default=None, max_length=200)

The notes field is optional. If the client does not provide it, its default value is None. If provided, it must be a string with a maximum length of 200 characters.

6. Request Validation Process

When a client sends a request, FastAPI performs validation before executing the endpoint function.

Parses the incoming JSON.

Validates the data against the Pydantic model.

Checks data types and field constraints.

Executes the endpoint function if validation succeeds.

Returns a validation error if the request is invalid.

7. Practical Testing

Tested the POST /expenses endpoint using Swagger UI:

http://127.0.0.1:8000/docs

Successful test

Sent valid expense data and received HTTP 200 OK.

Validation test cases

Test

Expected result

Outcome

Valid expense data

200 OK

Passed

Empty description

422

Passed

Negative amount

422

Passed

Missing required category

422

Passed

Invalid amount data type

422

Passed

Category shorter than 3 characters

422

Passed

Notes longer than 200 characters

422

Passed

Notes omitted

Accepted with default None

Passed

Notes provided with valid text

Accepted

Passed

8. Important Concepts Learned

BaseModel defines the expected structure of request data.

Pydantic validates incoming data.

Field() adds constraints to model attributes.

Type hints help FastAPI validate data types.

Optional and nullable are different concepts.

HTTP 422 indicates that request data failed validation.

FastAPI automatically generates detailed validation error responses.

9. Day 5 Outcome

Successfully implemented a POST endpoint using FastAPI and Pydantic.

The API can receive expense details, validate incoming request data, reject invalid inputs, and return valid expense data.
