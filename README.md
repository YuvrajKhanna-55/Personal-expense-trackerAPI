# Personal Expense Tracker API

A learning project built with Django and Django REST Framework (DRF). It provides
an API for managing personal income, expenses, categories, and savings goals.

The project is intended to help learners practice how APIs work and how to build
one with Django: database models, serializers, validation, authentication,
permissions, CRUD endpoints, filtering, pagination, aggregate queries, testing,
and migrations.

> This is an educational project, not a financial product. Review and strengthen
> its security and deployment configuration before using it with real financial
> data or exposing it publicly.

## What You Can Learn

### API and REST basics

- Resources are exposed through URLs such as `/transactions/` and `/categories/`.
- HTTP methods express the operation:
  - `GET`: read resources
  - `POST`: create a resource
  - `PUT`: replace a resource
  - `PATCH`: partially update a resource
  - `DELETE`: delete a resource
- Data is exchanged as JSON. DRF also provides browsable HTML pages for trying
  API requests in a browser.
- HTTP status codes communicate the result. For example, `200` means success,
  `201` means created, `204` means deleted, `400` means invalid input, `401`
  means unauthenticated, and `404` means the requested resource is unavailable.

### Django and DRF concepts in this project

- **Models and ORM:** `Category`, `Transaction`, and `SavingsGoal` describe
  database records; Django's ORM reads and writes them.
- **Relationships:** each record belongs to a Django user; a transaction also
  references a category.
- **Serializers:** convert model instances to/from API data and validate input.
- **ViewSets and routers:** `ModelViewSet` provides standard CRUD actions and a
  DRF router creates their URLs.
- **Authentication:** users can register and log in. API clients can authenticate
  with DRF tokens; browser users can use Django session login.
- **Permissions and data isolation:** protected endpoints require authentication,
  and querysets are restricted to the signed-in user.
- **Filtering and search:** transaction lists can be narrowed with query-string
  parameters.
- **Pagination:** transaction and other list responses are limited to 20 results
  per page by default.
- **Aggregation:** summary and monthly endpoints use database aggregation.
- **Migrations:** model changes are translated into database schema changes.
- **Tests:** API tests verify authentication, creating data, and user isolation.

## Features

- Register an account and receive an authentication token.
- Log in and receive a token.
- Create, list, update, and delete your own categories.
- Record income and expenses using decimal amounts.
- Create, list, update, and delete your own transactions.
- Create and track savings goals.
- Search transactions by title.
- Filter transactions by type, category, and date range.
- View total income, expenses, and income minus expenses.
- View monthly totals grouped by transaction type.
- Manage records through Django Admin.

## Data Models

### Category

A user-owned label with a name and a type: `income` or `expense`. A user cannot
create a duplicate category with the same name and type.

### Transaction

A user's income or expense, containing a category, title, positive amount, type,
date, optional description, and timestamps. Its category must belong to the same
user, and the category type must match the transaction type.

### SavingsGoal

A user's goal with a target amount, saved amount, and optional deadline. The API
returns the remaining amount and progress percentage. The saved amount is updated
directly on the goal; it is not automatically linked to transactions.

## Tech Stack

- Python 3.10+
- Django 5.2
- Django REST Framework 3.16
- SQLite for local development
- `python-dotenv` for optional local environment variables

## Run Locally on Windows

Open PowerShell in this project folder:

```powershell
cd "C:\Users\Yuvraj Khanna\Desktop\DjangoRest_Framework\peoplehub"
```

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt's activation script
(`venv\Scripts\activate.bat`) or run the commands below using `venv\Scripts\python.exe`.

Install dependencies, create/update the database, and start the development
server:

```powershell
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open the API root in a browser:

```text
http://127.0.0.1:8000/
```

Stop the server with `Ctrl+C`.

### Optional: create an admin account

```powershell
python manage.py createsuperuser
```

Then visit `http://127.0.0.1:8000/admin/`.

## Environment Configuration

The project loads environment variables from `.env` when present. To create a
local `.env` file:

```powershell
Copy-Item .env.example .env
```

Set values in `.env`:

```dotenv
DJANGO_SECRET_KEY=use-a-long-random-secret-for-local-development
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
```

The default settings are for local learning only. Do not deploy with the
development secret key or `DEBUG=True`. Use a private, strong secret, set
`DEBUG=False`, and configure `DJANGO_ALLOWED_HOSTS` for the deployment host.
Never commit `.env` or production credentials.

## Authentication

All category, transaction, and savings endpoints require authentication.

### Register and receive a token

`POST /auth/register/`

```json
{
  "username": "alex",
  "password": "choose-a-strong-password",
  "email": "alex@example.com"
}
```

The response includes the token and basic user details:

```json
{
  "token": "your-token",
  "user": {
    "id": 1,
    "username": "alex"
  }
}
```

### Log in and receive a token

`POST /auth/login/`

```json
{
  "username": "alex",
  "password": "choose-a-strong-password"
}
```

For Postman or another API client, send the token with every protected request:

```http
Authorization: Token your-token
```

For browser use, visit `http://127.0.0.1:8000/api-auth/login/` and sign in with
the user's username and password. This uses Django session authentication. The
token login endpoint returns a token in its JSON response; it does not display
an input field for entering a token in the browser.

## API Endpoints

All paths below are relative to `http://127.0.0.1:8000`. Protected routes require
the token header above, unless you are signed in through the browser session.

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/auth/register/` | Register a user and receive a token |
| `POST` | `/auth/login/` | Log in and receive a token |
| `GET` | `/api-auth/login/` | Browser session login |
| `GET` | `/categories/` | List your categories |
| `POST` | `/categories/` | Create a category |
| `GET` | `/categories/{id}/` | Retrieve one of your categories |
| `PUT`, `PATCH` | `/categories/{id}/` | Update one of your categories |
| `DELETE` | `/categories/{id}/` | Delete one of your categories |
| `GET` | `/transactions/` | List your transactions |
| `POST` | `/transactions/` | Create a transaction |
| `GET` | `/transactions/{id}/` | Retrieve one of your transactions |
| `PUT`, `PATCH` | `/transactions/{id}/` | Update one of your transactions |
| `DELETE` | `/transactions/{id}/` | Delete one of your transactions |
| `GET` | `/transactions/summary/` | View your income, expenses, and balance |
| `GET` | `/transactions/monthly/` | View your monthly totals by type |
| `GET` | `/savings/` | List your savings goals |
| `POST` | `/savings/` | Create a savings goal |
| `GET` | `/savings/{id}/` | Retrieve one of your goals |
| `PUT`, `PATCH` | `/savings/{id}/` | Update one of your goals |
| `DELETE` | `/savings/{id}/` | Delete one of your goals |

`{id}` is the numeric ID returned when a resource is created. List endpoints are
paginated and return a response containing `count`, `next`, `previous`, and
`results`.

## Example Workflow

The following examples use PowerShell and assume the server is running.

### 1. Register a user

```powershell
$base = "http://127.0.0.1:8000"
$user = @{
    username = "alex"
    password = "choose-a-strong-password"
    email = "alex@example.com"
} | ConvertTo-Json

$account = Invoke-RestMethod -Method Post -Uri "$base/auth/register/" `
    -ContentType "application/json" -Body $user
$token = $account.token
$headers = @{ Authorization = "Token $token" }
```

If that username already exists, choose another username or use the login
endpoint to obtain its token.

### 2. Create income and expense categories

```powershell
$foodBody = @{ name = "Food"; type = "expense" } | ConvertTo-Json
$food = Invoke-RestMethod -Method Post -Uri "$base/categories/" `
    -Headers $headers -ContentType "application/json" -Body $foodBody

$salaryBody = @{ name = "Salary"; type = "income" } | ConvertTo-Json
$salary = Invoke-RestMethod -Method Post -Uri "$base/categories/" `
    -Headers $headers -ContentType "application/json" -Body $salaryBody
```

### 3. Record an expense

```powershell
$expenseBody = @{
    category = $food.id
    title = "Lunch"
    amount = "250.00"
    type = "expense"
    date = "2026-11-29"
    description = "Lunch with friends"
} | ConvertTo-Json

$expense = Invoke-RestMethod -Method Post -Uri "$base/transactions/" `
    -Headers $headers -ContentType "application/json" -Body $expenseBody
```

Create income in the same way, using the income category ID, `"type" = "income"`,
and its amount and date.

### 4. Read, filter, and search transactions

```powershell
Invoke-RestMethod -Method Get -Uri "$base/transactions/" -Headers $headers
Invoke-RestMethod -Method Get -Uri "$base/transactions/?type=expense" -Headers $headers
Invoke-RestMethod -Method Get -Uri "$base/transactions/?search=lunch" -Headers $headers
Invoke-RestMethod -Method Get `
    -Uri "$base/transactions/?start_date=2026-11-01&end_date=2026-11-30" `
    -Headers $headers
```

Supported query parameters are:

| Parameter | Example | Behavior |
|---|---|---|
| `type` | `?type=income` | Select `income` or `expense` transactions |
| `category` | `?category=1` | Select a category by ID |
| `start_date` | `?start_date=2026-11-01` | Include transactions on/after this date |
| `end_date` | `?end_date=2026-11-30` | Include transactions on/before this date |
| `search` | `?search=lunch` | Case-insensitive search in transaction titles |

### 5. Read the financial summaries

```powershell
Invoke-RestMethod -Method Get -Uri "$base/transactions/summary/" -Headers $headers
Invoke-RestMethod -Method Get -Uri "$base/transactions/monthly/" -Headers $headers
```

The summary returns total income, total expenses, and income minus expenses.
Monthly results group transaction amounts by month and type. These are summaries
of transactions; savings goals are separate records and do not change these
totals.

### 6. Create a savings goal

```powershell
$goalBody = @{
    name = "Emergency fund"
    target_amount = "50000.00"
    saved_amount = "5000.00"
    deadline = "2027-06-01"
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri "$base/savings/" `
    -Headers $headers -ContentType "application/json" -Body $goalBody
```

`deadline` is optional. The response includes `remaining_amount` and
`progress_percentage`.

## User Data Isolation

Each protected view filters records to the authenticated user. Object access
uses an ownership permission as an additional check. When a user tries to access
another user's record by ID, the record is not in that user's queryset and the
API responds with `404 Not Found`.

The API also checks that a transaction uses a category owned by the same user
and that the category's type matches the transaction type. Never trust a user ID
sent by the client: the API sets ownership from the authenticated request.

## Run Tests and Check the Project

Run the automated tests:

```powershell
python manage.py test
```

Check Django configuration:

```powershell
python manage.py check
```

If you change models, create and apply migrations:

```powershell
python manage.py makemigrations
python manage.py migrate
```

## Project Layout

```text
peoplehub/
├── api/
│   ├── migrations/       # Database schema history
│   ├── models.py         # Category, Transaction, SavingsGoal
│   ├── serializers.py    # API representation and input validation
│   ├── tests.py          # API and data isolation tests
│   ├── urls.py           # DRF router registrations
│   └── views.py          # CRUD, permissions, filters, summaries
├── peoplehub/
│   ├── settings.py       # Django and DRF configuration
│   └── urls.py           # Root URL configuration
├── user_auth/
│   ├── tests.py          # Registration and login tests
│   ├── urls.py           # Authentication endpoints
│   └── views.py          # Registration and token login
├── .env.example          # Example local environment variables
├── manage.py
└── requirements.txt
```

## Learning Exercises

Once the existing API makes sense, try extending it:

- Add category filtering and date-range filtering tests.
- Add password validation to the registration API.
- Add a user profile endpoint and a token logout/revocation endpoint.
- Add a configurable page size and ordering.
- Add a monthly budget model and budget-versus-spending report.
- Add a currency field and decide how summaries should handle multiple currencies.
- Add tests for invalid amounts, mismatched category types, and invalid dates.
- Add PostgreSQL configuration and deployment documentation.
- Add OpenAPI/Swagger documentation.

## Important Notes and Future Improvements

- The project uses SQLite for convenient local development. Consider PostgreSQL
  for a deployed application.
- The database file is local development data and should not be committed.
- Token authentication tokens do not expire by default. A real application
  should consider token rotation, expiry, or an authentication approach such as
  JWT, and implement logout/revocation behavior.
- Registration currently checks required fields and duplicate usernames, but
  does not apply Django's configured password validators through a serializer.
- There is no frontend; the API can be explored through DRF's browser pages,
  PowerShell, Postman, or another HTTP client.
- Do not use real or sensitive financial information in this learning project.


