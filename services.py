from models import Book
from sqlalchemy.orm import Session
from schemas import BookCreate, BookUpdate


def create_book(db: Session, data: BookCreate):
    book_instance = Book(**data.model_dump())
    db.add(book_instance)
    db.commit()
    db.refresh(book_instance)
    return book_instance


def get_books(db: Session):
    return db.query(Book).all()


def get_book(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()

def update_book(db: Session, book: BookUpdate, book_id: int):
    book_queryset = db.query(Book).filter(Book.id == book_id).first()
    if book_queryset:
        for key, value in book.model_dump(exclude_unset=True).items():
            if value is not None and (not isinstance(value, str) or value.strip() != ""):
                setattr(book_queryset, key, value)
        db.commit()
        db.refresh(book_queryset)
    return book_queryset
