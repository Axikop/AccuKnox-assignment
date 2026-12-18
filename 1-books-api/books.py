import sqlite3
import requests

# Step 1: Fetching Data from the API
URL = "https://openlibrary.org/search.json"
PARAMS = {
    "q": "self help",
    "limit": 20,
    "fields": "title,author_name,first_publish_year",
}


def fetch_books():
    response = requests.get(URL, params=PARAMS, timeout=10)

    response.raise_for_status()

    data = response.json()
    results = data.get("docs", [])

    # Convert each record into (title, author, publication_year)
    books = []
    for item in results:
        title = item.get("title")
        if not title:
            continue  # skip records without a title
        authors = item.get("author_name") or ["Unknown"]
        author = ", ".join(authors)  
        year = item.get("first_publish_year")  
        books.append((title, author, year))
    return books


# Step 2: Storing Data in a SQLite Database
def save_books(books):
    db = sqlite3.connect("books.db")

    db.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            publication_year INTEGER,
            UNIQUE (title, author)
        )
    """)

    # Insert the data into the table (duplicates are skipped)
    db.executemany(
        "INSERT OR IGNORE INTO books (title, author, publication_year) VALUES (?, ?, ?)",
        books
    )
    db.commit()
    print(f"Fetched {len(books)} books, {db.total_changes} new ones stored.")
    db.close()


# Step 3: Displaying the Data from the database
def show_books():
    db = sqlite3.connect("books.db")
    rows = db.execute(
        "SELECT title, author, publication_year FROM books ORDER BY publication_year"
    ).fetchall()
    db.close()

    print(f"\n{'Year':<6} {'Title':<45} Author")
    print("-" * 85)
    for title, author, year in rows:
        print(f"{str(year or 'N/A'):<8} {title[:40]:<43} {author[:30]}")
    print(f"\nTotal books in database: {len(rows)}")


def main():
    try:
        books = fetch_books()
    except requests.RequestException as err:
        print("Could not fetch data from the API:", err)
        return

    save_books(books)
    show_books()


if __name__ == "__main__":
    main()