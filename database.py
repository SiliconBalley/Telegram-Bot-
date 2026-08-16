import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="BotShop@2026!",
    database="botshop"
)

cursor = db.cursor()
#print("Terhubung ke mySQL")

cursor.execute("""
    SELECT *
    FROM logs
    WHERE tanggal >= '2026-08-10 00:00:00'
      AND tanggal < '2026-08-11 00:00:00'
""")

data = cursor.fetchall()

for log in data:
    print(log)


