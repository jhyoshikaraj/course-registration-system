import sqlite3

conn = sqlite3.connect("course_registration.db")
cur = conn.cursor()

# Create tables
cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS courses (
    course_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_name TEXT NOT NULL,
    capacity INTEGER NOT NULL
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS enrollments (
    enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    course_id INTEGER,
    FOREIGN KEY(student_id) REFERENCES students(student_id),
    FOREIGN KEY(course_id) REFERENCES courses(course_id),
    UNIQUE(student_id, course_id)
)
""")

# Insert sample data
cur.execute("INSERT INTO students (name, email) VALUES ('Aarav Sharma', 'aarav@example.com')")
cur.execute("INSERT INTO students (name, email) VALUES ('Diya Patel', 'diya@example.com')")

cur.execute("INSERT INTO courses (course_name, capacity) VALUES ('Database Systems', 3)")
cur.execute("INSERT INTO courses (course_name, capacity) VALUES ('Operating Systems', 2)")
cur.execute("INSERT INTO courses (course_name, capacity) VALUES ('Python Programming', 4)")

conn.commit()
conn.close()

print("Database created successfully!")
