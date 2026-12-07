from fastapi import FastAPI

from routes import books

app = FastAPI(title="Books API", version="1.0")

app.include_router(router=books.router, prefix="/books", tags=["Books"])
