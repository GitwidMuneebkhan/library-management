from sqlalchemy.orm import Session
from sqlalchemy import or_
from datetime import datetime, timezone
import models, schemas


def add_book(db: Session, payload: schemas.BookCreate) -> models.Book:
    book = models.Book(**payload.model_dump())
    db.add(book)
    db.commit()
    db.refresh(book)
    return book


def get_books(db: Session, available: bool = None, genre: str = None):
    q = db.query(models.Book)
    if available is not None:
        q = q.filter(models.Book.is_available == available)
    if genre:
        q = q.filter(models.Book.genre.ilike(f"%{genre}%"))
    return q.all()


def search_books(db: Session, query: str):
    return db.query(models.Book).filter(
        or_(
            models.Book.title.ilike(f"%{query}%"),
            models.Book.author.ilike(f"%{query}%"),
        )
    ).all()


def get_book(db: Session, book_id: int):
    return db.query(models.Book).filter(models.Book.id == book_id).first()


def delete_book(db: Session, book_id: int) -> bool:
    book = get_book(db, book_id)
    if not book:
        return False
    db.delete(book)
    db.commit()
    return True


def add_member(db: Session, payload: schemas.MemberCreate) -> models.Member:
    member = models.Member(**payload.model_dump())
    db.add(member)
    db.commit()
    db.refresh(member)
    return member


def get_members(db: Session):
    return db.query(models.Member).all()


def borrow_book(db: Session, member_id: int, book_id: int) -> dict:
    book = get_book(db, book_id)
    if not book:
        return {"error": "Book not found"}
    if not book.is_available:
        return {"error": "Book is currently not available"}
    record = models.BorrowRecord(book_id=book_id, member_id=member_id)
    book.is_available = False
    db.add(record)
    db.commit()
    db.refresh(record)
    return {"message": "Book borrowed successfully", "borrow_id": record.id}


def return_book(db: Session, borrow_id: int) -> dict:
    record = db.query(models.BorrowRecord).filter(models.BorrowRecord.id == borrow_id).first()
    if not record:
        return {"error": "Borrow record not found"}
    if record.is_returned:
        return {"error": "Book already returned"}
    record.is_returned = True
    record.returned_at = datetime.now(timezone.utc)
    record.book.is_available = True
    db.commit()
    return {"message": "Book returned successfully"}


def get_member_history(db: Session, member_id: int):
    records = db.query(models.BorrowRecord).filter(models.BorrowRecord.member_id == member_id).all()
    return [
        {
            "borrow_id": r.id,
            "book": r.book.title,
            "author": r.book.author,
            "borrowed_at": r.borrowed_at,
            "returned_at": r.returned_at,
            "is_returned": r.is_returned,
        }
        for r in records
    ]
