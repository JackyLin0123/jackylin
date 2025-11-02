from mysql_helper import MySqlHelper

db = MySqlHelper(
    host="127.0.0.1",
    user="root",
    password="123456",
    database="school"
)

print("查\n")
rows = db.query("SELECT * FROM students")
for r in rows:
    print(r)

print("\n增\n")
db.execute(
    "INSERT INTO students (student_id, name, height_cm) VALUES (%s, %s, %s)",
    ("20250099", "TestUser", 180.5)
)
rows = db.query("SELECT * FROM students")
for r in rows:
    print(r)
print("\n改\n")
db.execute(
    "UPDATE students SET height_cm = %s WHERE student_id = %s",
    (185.0, "20250099")
)
rows = db.query("SELECT * FROM students")
for r in rows:
    print(r)
print("\n删\n")
db.execute(
    "DELETE FROM students WHERE student_id = %s",
    ("20250099",)
)
rows = db.query("SELECT * FROM students")
for r in rows:
    print(r)
