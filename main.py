from fastapi import FastAPI


books = [
  {
    "id": 1,
    "title": "The Hidden Path",
    "author": "Amelia Gray",
    "genre": "Mystery",
    "published_year": 2021,
    "rating": 4.6,
    "price": 14.99,
    "available": True
  },
  {
    "id": 2,
    "title": "Echoes of Tomorrow",
    "author": "Liam Bennett",
    "genre": "Science Fiction",
    "published_year": 2019,
    "rating": 4.3,
    "price": 17.5,
    "available": False
  },
  {
    "id": 3,
    "title": "The Rose Garden",
    "author": "Sophia Carter",
    "genre": "Romance",
    "published_year": 2020,
    "rating": 4.8,
    "price": 12.0,
    "available": True
  },
  {
    "id": 4,
    "title": "Beneath the Waves",
    "author": "Oliver Scott",
    "genre": "Adventure",
    "published_year": 2018,
    "rating": 4.1,
    "price": 10.99,
    "available": True
  },
  {
    "id": 5,
    "title": "The Last Chronicle",
    "author": "Isabella Moore",
    "genre": "Historical Fiction",
    "published_year": 2022,
    "rating": 4.9,
    "price": 19.75,
    "available": True
  }
]



app = FastAPI()

@app.get("/books/{book_id}")
async def GetBook(book_id : int):
    for book in books:
        # .casefold
        # print(book.get('title')?.casefiold())
        if book['id'] == book_id:
            return book