REST Architecture and API Design

1. What is REST?

REST stands for **Representational State Transfer**.

It is an architectural style used to design web APIs that allow clients and servers to communicate over HTTP.

REST provides guidelines for structuring API endpoints and handling resources.

For example, in an Expense Management application, the frontend communicates with the backend through REST APIs to:

- Create expenses.
- Retrieve expenses.
- Update existing expenses.
- Delete expenses.
- Retrieve expense summaries.

Example:

```http
GET /expenses
```

The backend retrieves the expenses and returns them to the frontend, usually in JSON format.

Benefits of REST

- Separation of frontend and backend.
- Consistent API structure.
- Easy communication between different applications.
- Scalability and maintainability.
- Independent development of client and server.

---

2. REST Architectural Constraints

REST follows six architectural constraints.

    1. Client-Server Architecture

The client and server have separate responsibilities.

- Client: Handles the user interface and user interactions.
- Server: Handles business logic, authentication and database operations.

    2. Statelessness

Every client request must contain all the information necessary for the server to process it.

The server does not depend on remembering previous client requests or session context.

For example, an authenticated request can include an access token:

```http
GET /expenses
Authorization: Bearer access_token
```

The backend validates the token and processes the request independently.

    3. Cacheability

Responses can be marked as cacheable so clients or intermediaries can reuse previously retrieved data.

This reduces unnecessary requests and improves performance.

    4. Uniform Interface

REST APIs follow a consistent interface for accessing and manipulating resources.

Example:

```http
GET    /expenses
POST   /expenses
GET    /expenses/10
PATCH  /expenses/10
DELETE /expenses/10
```

HTTP methods define the operation, while URLs identify the resources.

    5. Layered System

The client does not need to know the internal architecture of the server.

A request may pass through multiple layers, such as:

Client → API Gateway → Backend Server → Database.

    6. Code on Demand (Optional)

The server can optionally send executable code to the client.

For example, JavaScript delivered to a browser and executed on the client side.

---

3. Resources and Endpoints

What is a Resource?

A resource is an entity or object that an API exposes and allows clients to access or manage.

Resources in our Expense Management application include:

1. Users
2. Expenses
3. Categories
4. Budgets

What is an Endpoint?

An endpoint is an API address through which a client accesses or manipulates a resource.

Examples:

```http
GET /expenses
GET /expenses/15
GET /categories
```

Resource Attributes vs Resources

Resource attributes describe a resource rather than representing independent resources.

For example, an Expense resource may contain:

```json
{
    "id": 1,
    "description": "Electricity Bill",
    "amount": 1800,
    "category": "Utilities",
    "date": "2026-12-15"
}
```

Here, description, amount, category and date are attributes of an expense.

---

4. HTTP Methods in REST APIs

HTTP methods define what operation the client wants to perform.

| Method | Purpose | Example |
|---|---|---|
| GET | Retrieve data | Retrieve all expenses |
| POST | Create a resource | Add a new expense |
| PUT | Replace a resource | Replace expense details |
| PATCH | Partially update a resource | Update expense amount |
| DELETE | Delete a resource | Delete an expense |

PUT vs PATCH

**PUT:** Generally replaces the complete resource representation.

**PATCH:** Updates only the specified fields of an existing resource.

Example:

Existing expense:

```json
{
    "id": 15,
    "description": "Dinner",
    "amount": 450,
    "category": "Food"
}
```

PATCH request:

```json
{
    "amount": 500
}
```

Only the amount is modified. The remaining attributes stay unchanged.

---

5. RESTful URL Design

REST APIs generally use resource-oriented URLs.

Use nouns instead of verbs because HTTP methods already describe the operation.

| Avoid | Prefer |
|---|---|
| /getExpenses | /expenses |
| /createExpense | /expenses |
| /deleteExpense/10 | /expenses/10 |
| /updateUser/5 | /users/5 |

Query Parameters

Query parameters are used for filtering, sorting and pagination.

Examples:

Filter expenses by category:

```http
GET /expenses?category=Food
```

Retrieve expenses for a particular month:

```http
GET /expenses?month=12&year=2026
```

Pagination:

```http
GET /expenses?page=1&limit=10
```

Multiple query parameters are separated using `&`.

RESTful URL Conventions

- Use plural nouns for resource collections.
- Use HTTP methods to define operations.
- Use resource IDs to access individual resources.
- Use query parameters for filtering and pagination.
- Avoid unnecessary verbs in URLs.
- Maintain consistency across API endpoints.

---

6. Expense Management Application — API Design

The following endpoints are designed for our Expense Management application.

| Requirement | HTTP Method | Endpoint |
|---|---|---|
| Retrieve all expenses | GET | /expenses |
| Retrieve one expense | GET | /expenses/{id} |
| Create an expense | POST | /expenses |
| Update expense details | PUT | /expenses/{id} |
| Partially update an expense | PATCH | /expenses/{id} |
| Delete an expense | DELETE | /expenses/{id} |
| Retrieve expenses by category | GET | /expenses?category=Food |
| Retrieve all categories | GET | /categories |
| Retrieve monthly expense summary | GET | /expenses/summary?month=12&year=2026 |

Example: Create an Expense

HTTP Request:

```http
POST /expenses
Content-Type: application/json
```

Request Body:

```json
{
    "description": "Electricity Bill",
    "amount": 1800,
    "category": "Utilities",
    "date": "2026-12-15"
}
```

The backend validates the request, creates the expense and stores it in the database.

A successful creation should return:

```http
201 Created
```

Example: Retrieve Expenses by Category

```http
GET /expenses?category=Food
```

The backend returns expenses belonging to the Food category.

Example: Monthly Expense Summary

```http
GET /expenses/summary?month=12&year=2026
```

The backend calculates and returns the expense summary for December 2026.

---
7. HTTP Status Codes

HTTP status codes communicate the result of a request.

| Status Code | Meaning | Example |
|---|---|---|
| 200 OK | Request successful | Successfully retrieving expenses |
| 201 Created | Resource created successfully | Creating a new expense |
| 400 Bad Request | Invalid request | Missing or invalid input |
| 401 Unauthorized | Authentication required or invalid | Invalid access token |
| 403 Forbidden | Access denied | User cannot access a restricted resource |
| 404 Not Found | Resource not found | Expense ID does not exist |
| 500 Internal Server Error | Unexpected server error | Unhandled backend exception |

Important distinction:

- `200 OK` is commonly used for successful retrieval.
- `201 Created` is the preferred response when a new resource is successfully created.
- `404 Not Found` is returned when the requested resource does not exist.

---

8. GET vs POST

| GET | POST |
|---|---|
| Retrieves data | Commonly creates or submits data |
| Should not modify server resources | Can modify server data |
| Generally uses URL parameters for filtering | Commonly sends data in the request body |
| Safe and idempotent | Not inherently idempotent |

Example GET:

```http
GET /expenses
```

Retrieves expenses from the backend.

Example POST:

```http
POST /expenses
```

Sends new expense information to the backend for processing and creation.

---

9. Important Concepts Learned

1. REST is an architectural style for designing web APIs.
2. REST uses a client-server architecture.
3. Statelessness means each request contains the information necessary for processing.
4. Resources represent entities managed by an application.
5. Endpoints provide access to resources.
6. HTTP methods define the operations performed on resources.
7. Query parameters are useful for filtering, sorting and pagination.
8. PUT generally replaces a resource, whereas PATCH partially updates it.
9. RESTful URLs should use consistent, resource-oriented naming conventions.
10. HTTP status codes communicate the result of API requests.

---

10. Day 2 Learning Outcome

**Topic:** REST Architecture and API Design

**Practical Application:** Designed RESTful endpoints for an Expense Management application.

**Key Skills Developed:**
- Understanding REST architecture.
- Identifying resources and endpoints.
- Designing RESTful URLs.
- Selecting appropriate HTTP methods.
- Working with JSON request bodies.
- Understanding HTTP status codes.
- Using query parameters for filtering and summaries.