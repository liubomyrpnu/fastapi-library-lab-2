from fastapi import APIRouter, Depends, HTTPException, Query, Path, status
from typing import List, Optional
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.book import Book, BookCreate, BookStatus
from app.services.book_service import BookService
from app.repository.book_repository import BookRepository
from app.database import get_db

router = APIRouter()

# Dependency
def get_book_service(db: AsyncSession = Depends(get_db)) -> BookService:
    return BookService(BookRepository(db))


@router.get("/", response_model=List[Book], status_code=status.HTTP_200_OK)
async def get_all_books(
    status: Optional[BookStatus] = Query(None, description="Фільтр за статусом"),
    author: Optional[str] = Query(None, description="Фільтр за автором"),
    sort_by: Optional[str] = Query(None, enum=["title", "year"]),
    sort_order: str = Query("asc", enum=["asc", "desc"]),
    limit: int = Query(10, ge=1, le=100, description="Limit-Offset пагінація"),
    offset: int = Query(0, ge=0, description="Limit-Offset пагінація"),
    service: BookService = Depends(get_book_service),
):
    """GET всіх книг з пагінацією (limit + offset), фільтрацією та сортуванням"""
    books = await service.get_all_books(
        status=status.value if status else None,
        author=author,
        sort_by=sort_by,
        sort_order=sort_order,
        limit=limit,
        offset=offset,
    )
    return books


@router.get("/{book_id}", response_model=Book, status_code=status.HTTP_200_OK)
async def get_book_by_id(
    book_id: UUID = Path(...),
    service: BookService = Depends(get_book_service),
):
    book = await service.get_book_by_id(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.post("/", response_model=Book, status_code=status.HTTP_201_CREATED)
async def create_book(
    book: BookCreate,
    service: BookService = Depends(get_book_service),
):
    return await service.create_book(book)


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(
    book_id: UUID = Path(...),
    service: BookService = Depends(get_book_service),
):
    await service.delete_book(book_id)