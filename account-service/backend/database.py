import sqlite3
from pathlib import Path

def get_db_path():
    current_dir = Path(__file__).parent
    return current_dir / 'db.sqlite3'


def init_database():
    db_path = get_db_path()
    db_path.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(str(db_path))
    cursor = conn.cursor()


    # Create new users table
    cursor.execute('''
        CREATE TABLE users (
            userid INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            surname TEXT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            gender TEXT CHECK(gender IN ('F', 'M')) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Insert test user
    cursor.execute('''
        INSERT INTO users (name, surname, username, password, gender)
        VALUES (?, ?, ?, ?, ?)
    ''', ('Eylül', 'Özatman', 'eylul', '123', 'F'))

    conn.commit()
    conn.close()

    print(f"DATABASE RESET & CREATED → {db_path}")


def get_db_connection():
    conn = sqlite3.connect(str(get_db_path()))
    conn.row_factory = sqlite3.Row
    return conn


# ------------------------------------
# MAIN BLOCK (Run directly)
# ------------------------------------
if __name__ == "__main__":
    print("Initializing database...")
    print("Done.")
