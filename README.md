# Inventory_Managment_sys
# Shop Inventory Management API

A simple inventory management project built using Python and FastAPI.

The project helps manage shop operations such as user registration, products, billing, stock, and expenses through APIs.

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Pydantic
- Swagger UI

## Project Features

### Completed
- User Registration
- Email Validation
- Password Hashing
- Duplicate Email Check

### Upcoming Features
- Login
- Dashboard
- Category Management
- Product Management
- Cart
- Billing
- Purchase History
- Supplier Management
- Daily Expense Tracker
- Help and Support

## Project Structure

```text
Project_Inventory_Managment/
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
└── .venv/
```

## File Description

- `app.py` - Contains API endpoints using @app.get and @app.post.
- `main.py` - Contains registration logic and password hashing.
- `requirements.txt` - Contains required Python packages.
- `README.md` - Contains project information and setup steps.

## Installation

### 1. Create a Virtual Environment

```powershell
python -m venv .venv
```

### 2. Activate Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Required Packages

```powershell
python -m pip install "fastapi[standard]" email-validator
```

### 4. Run the API

```powershell
python -m uvicorn app:app --reload
```

### 5. Open Swagger UI

Open the following URL in your browser

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Home page |
| POST | /register | Register a new user |

## Registration API

**Method** - POST

**Endpoint** - /register

### Request Body

```json
{
  "name": "user",
  "email": "user@example.com",
  "password": "test12345"
}
```

### Response

```json
{
  "message": "Registration successful"
}
```

### Status Codes

| Status Code | Description |
|-------------|-------------|
| 201 | Registration successful |
| 400 | Password is too short |
| 409 | Email already registered |
| 422 | Invalid or missing input |

## How Registration Works

1. User sends registration details.
2. API checks the email.
3. API checks if the email already exists.
4. API checks the password length.
5. Password is hashed.
6. User details are saved.
7. API returns a success message.

## Testing

1. Open Swagger UI.
2. Click POST /register.
3. Click Try it out.
4. Enter user details.
5. Click Execute.
6. Check the response and status code.

## Password Security

Passwords are hashed using PBKDF2 with a random salt.

The original password is not stored.

## Current Limitations

- User data is stored in a Python dictionary.
- User data is lost when the server restarts.
- Database and login features will be added later.

## Future Improvements

- Add SQLite database.
- Add login and authentication.
- Add product and stock management.
- Add billing and purchase history.
- Add daily expense and profit reports.

## Author

Amit
