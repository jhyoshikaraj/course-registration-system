from db_connection import get_connection
from utils import print_line

def view_courses():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM courses")
    rows = cur.fetchall()

    print_line()
    print("Available Courses")
    print_line()

    for r in rows:
        print(f"ID: {r[0]} | Course: {r[1]} | Capacity: {r[2]}")

    print_line()
    conn.close()

# Example run
if __name__ == "__main__":
    view_courses()
