import csv
import sqlite3

# Read CSV and insert into SQLite
with sqlite3.connect("users.db") as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER,
            name TEXT,
            email TEXT UNIQUE NOT NULL
        )
    """)

    #open the file and create rows
    with open("users.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        records = [
            (row["name"].strip(), row["email"].strip())
            for row in reader
        ]

    #insert into the sql database table
    conn.executemany("""
        INSERT OR IGNORE INTO users (name, email)
        VALUES (?, ?)
    """, records)

    #print the data from the sql 
    print("Stored users:")
    for row in conn.execute("SELECT * FROM users"):
        print(row)