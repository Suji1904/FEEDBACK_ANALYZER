""" All the database work lives here
keeping the database code in its 
own file makes app.py shorter and easier to read
. app.py just imports these functions and uses them. """


import sqlite3
# Our database file.it stores every review we ever analyze.DB_FILE = "feedback.db"
DB_FILE = "feedback.db"


def init_db():
    """Create the feedback table the first time we run."""
    conn = sqlite3.connect(DB_FILE)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY,
            review TEXT,
            label TEXT,
            score INTEGER,
            theme TEXT
        )
    
    """)
    conn.commit()
    conn.close()


def save_results(results):
    """Save analyzed reviews to the feedback table."""
    conn = sqlite3.connect(DB_FILE)
    try:
        conn.executemany(
            """
            INSERT INTO feedback (review, label, score, theme)
            VALUES (?, ?, ?, ?)
            """,
            [
                (result["review"], result["label"],
                 result["score"], result["theme"])
                for result in results
            ],
        )
        conn.commit()
    finally:
        conn.close()


def load_history():
    """Return saved reviews as (review, label, score, theme) rows."""
    conn = sqlite3.connect(DB_FILE)
    try:
        return conn.execute(
            "SELECT review, label, score, theme FROM feedback"
        ).fetchall()
    finally:
        conn.close()
