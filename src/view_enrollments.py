from db_connection import get_connection
from utils import print_line

def view_enrollments():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT e.enrollment_id, s.name, s.email, c.course_name
        FROM enrollments e
        JOIN students s ON e.student_id = s.student_id
        JOIN courses c ON e.course_id = c.course_id
        ORDER BY e.enrollment_id
    """)

    rows = cur.fetchall()

    print_line()
    print("ENROLLMENT LIST")
    print_line()

    if not rows:
        print("No enrollments found.")
    else:
        for r in rows:
            print(f"Enrollment ID: {r[0]}")
            print(f"Student: {r[1]} ({r[2]})")
            print(f"Course: {r[3]}")
            print_line()

    conn.close()

# Example run
if __name__ == "__main__":
    view_enrollments()
