import pymysql

conn = pymysql.connect(
    host="127.0.0.1",
    user="root",
    password="123456",  
    database="school",
    charset="utf8mb4"
)


cursor = conn.cursor()


cursor.execute("SELECT * FROM students;")


rows = cursor.fetchall()


for row in rows:
    print(row)


cursor.close()
conn.close()
