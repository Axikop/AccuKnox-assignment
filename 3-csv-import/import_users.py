
import csv
import sqlite3


def main():
    conn = sqlite3.connect('users.db')

    cur = conn.cursor() # creating a cursor object

    cur.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    ''')

    try:
        with open('users.csv', 'r', newline='', encoding='utf-8') as f:
            reader = csv.reader(f)

            next(reader, None)  # skip the first row of CSV file

            for row in reader:

                # Skip rows that don't have exactly name and email
                if len(row) != 2:
                    print("Skipping invalid row:", row)
                    continue

                # Remove extra spaces
                name = row[0].strip()
                email = row[1].strip()

                if not name or not email:
                    print("Skipping empty row:", row)
                    continue

                # Skip rows if email does not contain @
                if '@' not in email:
                    print("Skipping invalid email:", email)
                    continue

                cur.execute(
                    'INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)',
                    (name, email)
                )

                if cur.rowcount == 0:
                    print("Duplicate email skipped:", email)

    except FileNotFoundError:
        print("users.csv not found")
        conn.close()
        return

    conn.commit()

    print(f"Done. {conn.total_changes} new users inserted.")

    conn.close()


if __name__ == "__main__":
    main()
