from fastapi import FastAPI, Depends
from orm import create_table, insert_book, get_one_book, get_all_books
from pydantic import BaseModel
import asyncio


app = FastAPI()

# drop_all_tables():    # Дропнуть все таблицы


@app.get("/book",
         summary="Вернуть книгу",
         tags=["Книги"])
async def get_book(book_id: int):
    books = await get_one_book(book_id)
    return books


@app.get("/books",
          summary="Вернуть все книги",
          tags=["Книги"]
          )
async def get_books():
    books = await get_all_books()
    return books


@app.post("/add_book",
          summary="Добавить книгу",
          tags=["Книги"])
async def add_book(title, author) -> dict:
    answer = await insert_book(title, author)
    return answer



