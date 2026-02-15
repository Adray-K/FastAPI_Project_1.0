from database import Base, async_engine, async_session_factory
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from models import BooksOrm


async def create_table():
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)


async def insert_book(title, author) -> dict:
    async with async_session_factory() as session:
        book = BooksOrm(title=title, author=author)
        session.add(book)
        await session.commit()
        return {"success": True, "Message": "Книга успешно добавлена"}


async def get_one_book(book_id: int) -> BooksOrm | None:
    async with async_session_factory() as session:
        stmt = select(BooksOrm).where(BooksOrm.id == book_id)
        result = await session.execute(stmt)
        book = result.scalars().first()
        return book


async def get_all_books() -> list[BooksOrm]| None:
    async with async_session_factory() as session:
        stmt = select(BooksOrm)
        result = await session.execute(stmt)
        books = result.scalars().all()
        return books