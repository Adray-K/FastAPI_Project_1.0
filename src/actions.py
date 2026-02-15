import asyncio
from orm import create_table, insert_book, get_one_book

book = {
    "title": "Конец Вечности",
    "author": "Айзек Азимов",
}



async def actions():
    await create_table()
    await insert_book(book)
    res_book = await get_one_book(book_id=1)
    res = {
        "title": res_book.title,
        "author": res_book.author,
    }
    print(res)
    print("actions completed!")


asyncio.run(actions())