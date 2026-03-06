from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class BookCreate(BaseModel):
    title: str
    author: str
    isbn: Optional[str] = None
    genre: Optional[str] = None
    year: Optional[int] = None


class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    isbn: Optional[str]
    genre: Optional[str]
    year: Optional[int]
    is_available: bool
    class Config:
        from_attributes = True


class MemberCreate(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None


class MemberResponse(BaseModel):
    id: int
    name: str
    email: str
    phone: Optional[str]
    joined_at: datetime
    class Config:
        from_attributes = True


class BorrowRequest(BaseModel):
    member_id: int
    book_id: int


class ReturnRequest(BaseModel):
    borrow_id: int
