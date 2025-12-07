from fastapi import FastAPI , Body
from pydantic import BaseModel , Field
from typing import Optional

app = FastAPI()


# adding the books
class Books():
  id : int
  title : str
  author : str
  description : str
  rating : int
  
  # constructor
  def __init__(self , id, title, author, description, rating):
    self.id = id
    self.title = title
    self.author = author
    self.description = description
    self.rating = rating
  
  
  
# book request validation

class BookRequest(BaseModel):
  id : Optional[int] = Field(description="not needed during creating" , default= None)
  title : str = Field(min_length=3)
  author : str = Field(min_length= 3)
  description : str = Field(min_length=3 , max_length=100)
  rating : int = Field(gt=-1, lt=6)

  # ADD EXMPALE FOR SCHEMA IN SWAGGER  
  model_config = {
    "json_schema_extra" : {
      "example" : {
        "title" : "One Forgien Trip",
        "author" : "Vishnu Muarya",
        "description" : "it is long story that can not be undone",
        "rating" : "4"
      }
    }
  }


BOOKS = [
  Books(1 , 'one indial girl', 'chetan bhagat', 'about a girl living in manhattan', 1),
  Books(2 , 'ek khidaki', 'chetan sharma', 'romantic and emotional', 3),
  Books(3 , 'book1', 'bhagat prashad', 'good and nice', 5),
  Books(4 , 'book2', 'vishnu', 'good for working men', 4),
  Books(5 , 'old village', 'shakhi ved', 'village life', 5)
]

@app.get('/books')
async def GetBooks():
  return BOOKS


@app.post('/books')
async def GetBooks(book_request : BookRequest):
  # print(book_request,'book_request' , type(book_request))
  # ** means changes it into key word argument from dict/object
  #   Books(
  #   id=6,
  #   title="New Book",
  #   author="Author Name",
  #   description="Some description",
  #   rating=5
  # )

  new_book = Books(**book_request.dict())
  # print(type(new_book),new_book,'new_book')
  BOOKS.append(FinfBookId(new_book))
  return new_book


@app.get('/book/{book_id}')
async def GetBookById(book_id : int):
  for i in range(len(BOOKS)):
    print(BOOKS[i].id, book_id ,BOOKS[i].id == book_id)
    if BOOKS[i].id == book_id:
      return BOOKS[i]

  return {"result" : "Not Found"}


@app.get('/book')
async def GetBookById(book_rating : int):
  BooksByRating = []
  for i in range(len(BOOKS)):
    if BOOKS[i].rating == book_rating:
      BooksByRating.append(BOOKS[i])
  if len(BooksByRating) > 0 :
    return BooksByRating
  else:
    return []


def FinfBookId(book : Books):
  
  book.id = 1 if len(BOOKS) == 0 else BOOKS[-1].id + 1
  
  # if len(BOOKS) > 0 :
  #   book.id = BOOKS[-1].id + 1
  # else:
  #   book.id = 1
    
  return book
    