from db_connection import get_connection
from utils import success, error

def enroll(student_id, course_id):
    try:
        conn = get_connection()
        cur = conn.cursor()

        # Check capacity
        cur.execute("SELECT COUNT(*) FROM enrollments WHERE course_id = ?", (course_id,))
        current = cur.fetchone()[0]

        cur.execute("SELECT capacity FROM courses WHERE course_id = ?", (course_id,))
        capacity = cur.fetchone()[0]

        if current >= capacity:
            error("Course is full")
            return

        cur.execute("INSERT INTO enrollments (student_id, course_id) VALUES (?, ?)",
                    (student_id, course_id))
        conn.commit()
        success("Enrollment successful")
    except Exception as e:
        error(str(e))
    finally:
        conn.close()

# Example run
if __name__ == "__main__":
    sid = int(input("Enter student ID: "))
    cid = int(input("Enter course ID: "))
    enroll(sid, cid)
