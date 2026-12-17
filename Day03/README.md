FastAPI Fundamentals

Objective

Learn the fundamentals of FastAPI and build my first API application using Python.

Topics Covered

1. Introduction to FastAPI

FastAPI is a modern Python framework used to build APIs.

It supports automatic API documentation through Swagger UI and ReDoc.

It uses Python type hints for validation and development support.

It supports asynchronous programming.

2. FastAPI vs Uvicorn

FastAPI: The Python framework used to create API endpoints and handle requests.

Uvicorn: An ASGI server used to run the FastAPI application.

3. Virtual Environment

Created and activated a Python virtual environment to manage project dependencies independently.

Commands used:

python -m venv venv
.\venv\Scripts\Activate.ps1
pip install "fastapi[standard]"

4. First FastAPI Application

Imported FastAPI and initialized an application instance:

from fastapi import FastAPI

app = FastAPI()

5. API Endpoints Created

Implemented the following GET endpoints:

HTTP Method

Endpoint

Purpose

GET

/

Welcome message

GET

/health

Check API health

GET

/about

Application information

GET

/version

Display API version

6. Running the Application

Started the development server using:

python -m uvicorn main:app --reload

Application URL: http://127.0.0.1:8000

Swagger UI: http://127.0.0.1:8000/docs

ReDoc: http://127.0.0.1:8000/redoc

7. Testing

Tested all four endpoints through Swagger UI.

Result: All four endpoints returned HTTP 200 OK with the expected JSON responses.

Key Learnings

Understanding how FastAPI applications are initialized.

Understanding the role of Uvicorn in running an API.

Creating API routes using decorators.

Connecting HTTP GET requests to Python functions.

Returning JSON responses from API endpoints.

Testing APIs through interactive Swagger documentation.

Outcome

Successfully created and tested my first FastAPI application with four working GET endpoints.