from fastapi import FastAPI, HTTPException

app = FastAPI()

# Sample book data
books = {
    "python basics": {
        "author": "John Doe",
        "publication_year": 2020
    },
    "fastapi guide": {
        "author": "Jane Smith",
        "publication_year": 2022
    },
    "learning sql": {
        "author": "Mark Johnson",
        "publication_year": 2019
    }
}


# 1. GET /
@app.get("/")
def home():
    return {"message": "Welcome to the Book Directory API"}


# 2. GET /health
@app.get("/health")
def health():
    return {"status": "API is running"}


# 3. GET /books
@app.get("/books")
def get_books():
    return {"available_books": list(books.keys())}


# 4. GET /books/{book_title}
@app.get("/books/{book_title}")
def get_book(book_title: str):
    book = books.get(book_title.lower())

    if not book:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    return {
        "title": book_title.title(),
        "author": book["author"],
        "publication_year": book["publication_year"]
    }