# I'm using sqlite as my db of choice because of a fer reasons.
# 1. It's light-weight and allows you to create in-memory db's which is really handy.
# 2. I'm familiar with it and have used it for previous coursework.  
import sqlite3

# func that creates a demo db + initialises it with some dummy data.
def create_demo_database():
    conn = sqlite3.connect(":memory:")
    conn.execute(
        "CREATE TABLE students (student_id INTEGER PRIMARY KEY, username TEXT, "
        "email TEXT, department TEXT)"
    )
    conn.execute("CREATE TABLE users (user_id INTEGER, password_hash TEXT)")
    conn.executemany(
        "INSERT INTO students (username, email, department) VALUES (?, ?, ?)",
        [
            ("alice01", "alice@uni.ac.uk", "Computing"),
            ("bob2026", "bob@uni.ac.uk", "Computing"),
            ("carol99", "carol@uni.ac.uk", "Law"),
            ("o'brien5", "obrien@uni.ac.uk", "Law"),
        ],
    )
    conn.execute("INSERT INTO users VALUES (1, 'SECRET_HASH_abc123')")
    conn.commit()
    return conn


# func that uses parameterised query to find student based on username + department.
# The ? are placeholders, and are filled in with the conn.execute() function.
def find_student(conn, username, department):
    query = (
        "SELECT student_id, email FROM students "
        "WHERE username = ? AND department = ?"
    )
    cursor = conn.execute(query, (username, department))
    return cursor.fetchall()


def main():
    conn = create_demo_database()

    tests = [
        ("Normal input", "alice01", "Computing"),
        ("Attack A: always-true OR", "' OR '1'='1' --", "Computing"),
        ("Attack B: stacked DROP", "'; DROP TABLE students; --", "x"),
    ]

    for label, username, department in tests:
        print(f"\n=== {label} ===")
        print(f"  username   = {username!r}")
        print(f"  department = {department!r}")
        print(f"    Result: {find_student(conn, username, department)}")

    # Confirm the table is still intact
    count = conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]
    print(f"\nStudents table still has {count} rows.")


if __name__ == "__main__":
    main()