from db_connection import get_connection
from utils import success, error

def register_student(name, email):
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO students (name, email) VALUES (?, ?)", (name, email))
        conn.commit()
        success("Student registered successfully")
    except Exception as e:
        error(str(e))
    finally:
        conn.close()

# Example run
if __name__ == "__main__":
    name = input("Enter student name: ")
    email = input("Enter student email: ")
    register_student(name, email)
