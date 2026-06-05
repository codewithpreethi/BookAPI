from fastapi import FastAPI
app=FastAPI()
@app.get("/books/{book_id}")
def get_book(book_id:int):
    return{
        "bookname":"the life",
        "author":"Sriprasanth",
        "price":100
    }

@app.post("/books")
def add_books(book_id:int,book_name:str,book_author:str,price:int):
    return{
        "book_id":book_id,
        "book_name": book_name,
        "book_author": book_author,
        "price": price
    }

@app.put("/books")
def put_books(book_id:int,book_name:str,book_author:str,price:int):
    return{
         "book_id":book_id,
        "book_name": book_name,
        "book_author": book_author,
        "price": price
    }
@app.delete("/books/{book_id}")
def delete_books(book_id:int):
    return{
        "book_id":book_id,
        "message":"book deleted"

    }

    