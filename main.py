from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
import sqlite3
import os
from datetime import datetime

app = FastAPI(title=" Bookshelf Manager", version="1.0.0")
templates = Jinja2Templates(directory="templates")
DB_PATH = os.path.join("data", "bookshelf.db")

def init_db():
    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            status TEXT DEFAULT 'To Read',
            rating INTEGER DEFAULT 0,
            note TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

init_db()

@app.get("/", response_class=HTMLResponse)
async def index(request: Request, status_filter: str = "all"):
    conn = get_db()
    if status_filter == "all":
        books = conn.execute("SELECT * FROM books ORDER BY created_at DESC").fetchall()
    else:
        books = conn.execute("SELECT * FROM books WHERE status = ? ORDER BY created_at DESC", (status_filter,)).fetchall()
    conn.close()
    return templates.TemplateResponse("index.html", {
        "request": request,
        "books": books,
        "current_filter": status_filter
    })

@app.post("/add")
async def add_book(title: str = Form(...), status: str = Form("To Read"), rating: int = Form(0), note: str = Form("")):
    conn = get_db()
    conn.execute("INSERT INTO books (title, status, rating, note) VALUES (?, ?, ?, ?)", (title, status, rating, note))
    conn.commit()
    conn.close()
    return RedirectResponse(url="/", status_code=303)

@app.post("/delete/{book_id}")
async def delete_book(book_id: int):
    conn = get_db()
    conn.execute("DELETE FROM books WHERE id = ?", (book_id,))
    conn.commit()
    conn.close()
    return RedirectResponse(url="/", status_code=303)

@app.post("/update/{book_id}")
async def update_book(book_id: int, status: str = Form(...), rating: int = Form(...), note: str = Form("")):
    conn = get_db()
    conn.execute("UPDATE books SET status=?, rating=?, note=? WHERE id=?", (status, rating, note, book_id))
    conn.commit()
    conn.close()
    return RedirectResponse(url="/", status_code=303)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)