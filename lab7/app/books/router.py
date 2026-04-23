from fastapi import APIRouter, Depends, Request
from app.auth.router import get_current_user, get_optional_user
from app.rate_limiter import rate_limiter

router = APIRouter()

books = []


def rate_limit_dep(request: Request, user: str = Depends(get_optional_user)):
    rate_limiter(request, user)


@router.get("/", dependencies=[Depends(rate_limit_dep)])
def get_books(user: str = Depends(get_current_user)):
    return books


@router.post("/", dependencies=[Depends(rate_limit_dep)])
def create_book(title: str, author: str, user: str = Depends(get_current_user)):
    book = {
        "id": len(books) + 1,
        "title": title,
        "author": author
    }
    books.append(book)
    return book


@router.get("/{book_id}", dependencies=[Depends(rate_limit_dep)])
def get_book(book_id: int, user: str = Depends(get_current_user)):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")


@router.delete("/{book_id}", dependencies=[Depends(rate_limit_dep)])
def delete_book(book_id: int, user: str = Depends(get_current_user)):
    global books
    books = [b for b in books if b["id"] != book_id]
    return {"message": "Deleted"}