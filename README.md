# AccuKnox Assignment

## Setup
```
pip install -r requirements.txt
```

## 1. Books API to SQLite
```
cd 1-books-api
python books.py
```

### Assumptions
- I used the Open Library API because it is free to use and does not require an API key.
- If a book does not have an author or publication year, the author is shown as "Unknown" and the year is displayed as "N/A".
- Duplicate books are ignored while storing records in the SQLite database.