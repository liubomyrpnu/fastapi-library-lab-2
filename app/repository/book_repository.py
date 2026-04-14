from typing import List, Optional
from uuid import UUID
from sqlalchemy import select, desc, asc
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.book import Book, BookStatus

class BookRepository:
    def __init__(self, db: AsyncSession):
        if db is None:
            raise ValueError("Database session cannot be None")
        self.db = db

    async def get_all(
        self,
        status: Optional[str] = None,
        author: Optional[str] = None,
        sort_by: Optional[str] = None,
        sort_order: str = "asc",
        limit: int = 10,
        offset: int = 0,
    ) -> List[Book]:
        query = select(Book)

        if status:
            query = query.where(Book.status == BookStatus(status))
        if author:
            query = query.where(Book.author.ilike(f"%{author}%"))

        if sort_by == "title":
            query = query.order_by(asc(Book.title) if sort_order == "asc" else desc(Book.title))
        elif sort_by == "year":
            query = query.order_by(asc(Book.year) if sort_order == "asc" else desc(Book.year))

        query = query.limit(limit).offset(offset)

        result = await self.db.execute(query)
        return result.scalars().all()

    async def get_by_id(self, book_id: UUID) -> Optional[Book]:
        query = select(Book).where(Book.id == book_id)
        result = await self.db.execute(query)
        return result.scalar_one_or_none()

    async def create(self, book_data: dict) -> Book:
        book = Book(**book_data)
        self.db.add(book)
        await self.db.commit()
        await self.db.refresh(book)
        return book

    async def delete(self, book_id: UUID) -> bool:
        book = await self.get_by_id(book_id)
        if book:
            await self.db.delete(book)
            await self.db.commit()
            return True
        return False