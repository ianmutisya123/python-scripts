import mysql.connector


conn = mysql.connector.connect(
    host="localhost",
    user="ian",
    password="1234",
    database="school"
)


if conn.is_connected():
    print("Connected successfully")


cursor = conn.cursor()


cursor.execute("SELECT * FROM students")

rows = cursor.fetchall()

for row in rows:
    print(row)


cursor.close()
conn.close()