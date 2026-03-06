from fastapi import FastAPI, HTTPException, Depends, Query
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas, crud

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library Management API", version="1.0.0")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ── Books ──────────────────────────────────────────────────────────────

@app.post("/books", response_model=schemas.BookResponse, status_code=201)
def add_book(payload: schemas.BookCreate, db: Session = Depends(get_db)):
    return crud.add_book(db, payload)


@app.get("/books", response_model=list[schemas.BookResponse])
def list_books(
    available: bool = Query(None, description="Filter by availability"),
    genre: str = Query(None),
    db: Session = Depends(get_db)
):
    return crud.get_books(db, available=available, genre=genre)


@app.get("/books/search", response_model=list[schemas.BookResponse])
def search_books(q: str = Query(..., description="Search by title or author"), db: Session = Depends(get_db)):
    return crud.search_books(db, q)


@app.get("/books/{book_id}", response_model=schemas.BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    if not crud.delete_book(db, book_id):
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": "Book deleted"}


# ── Members ────────────────────────────────────────────────────────────

@app.post("/members", response_model=schemas.MemberResponse, status_code=201)
def register_member(payload: schemas.MemberCreate, db: Session = Depends(get_db)):
    return crud.add_member(db, payload)


@app.get("/members", response_model=list[schemas.MemberResponse])
def list_members(db: Session = Depends(get_db)):
    return crud.get_members(db)


# ── Borrowing ──────────────────────────────────────────────────────────

@app.post("/borrow")
def borrow_book(payload: schemas.BorrowRequest, db: Session = Depends(get_db)):
    result = crud.borrow_book(db, payload.member_id, payload.book_id)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


@app.post("/return")
def return_book(payload: schemas.ReturnRequest, db: Session = Depends(get_db)):
    result = crud.return_book(db, payload.borrow_id)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


@app.get("/members/{member_id}/history")
def borrow_history(member_id: int, db: Session = Depends(get_db)):
    return crud.get_member_history(db, member_id)
