import requests
import sqlite3

# Getting api data from openlibrary
url = "https://openlibrary.org/search.json"
params={
    "q": "computer science",
    "fields": "title,author_name,first_publish_year",
    "limit": 15
}

#variables to access the above made variables 
response = requests.get(url,params=params,timeout=15)
response.raise_for_status()
books = response.json()["docs"]

# creating sqli database
with sqlite3.connect("books.db") as conn:
    conn.execute("""
    CREATE TABLE IF NOT EXISTS books(
    id INTEGER,
    title TEXT,
    author TEXT,
    publication_year INTERGER
    )
""")

    #Request revisting 
    conn.execute("DELETE FROM books")

    #get data into books
    records = [
        (
            book.get("title", "Unknown"),
            ", ".join(book.get("author_name", [])) or "Unknown",
            book.get("first_publish_year")
        )
        for book in books
    ]

    #insert the data into sql database
    conn.executemany("""
        INSERT INTO books (title, author, publication_year)
        VALUES (?, ?, ?)
    """, records)

    # get the data from sql and display stored records
    for row in conn.execute(
        "SELECT title, author, publication_year FROM books"
    ):
        print(row)