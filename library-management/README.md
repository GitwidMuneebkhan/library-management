# Library Management API

A RESTful library management system built with **FastAPI** and **PostgreSQL**. Manages books, members, and borrowing records.

## Features
- Add, list, search, and delete books
- Register library members
- Borrow and return books with availability tracking
- Full borrowing history per member
- Filter books by availability or genre
- Search books by title or author

## Tech Stack
- Python 3.11+, FastAPI, SQLAlchemy, PostgreSQL, Pydantic

## Project Structure
```
library-management/
├── main.py       # API routes
├── models.py     # Book, Member, BorrowRecord ORM models
├── schemas.py    # Pydantic schemas
├── crud.py       # DB operations
├── database.py   # Connection config
└── requirements.txt
```

## Setup
```bash
pip install -r requirements.txt
# Configure DB in database.py
uvicorn main:app --reload
```

## Key Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/books` | Add a book |
| GET | `/books` | List/filter books |
| GET | `/books/search?q=` | Search by title/author |
| POST | `/members` | Register member |
| POST | `/borrow` | Borrow a book |
| POST | `/return` | Return a book |
| GET | `/members/{id}/history` | Borrow history |
