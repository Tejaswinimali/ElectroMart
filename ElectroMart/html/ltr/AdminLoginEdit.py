#!C:\Python312\python.exe
import cgi
import cgitb
import mysql.connector

cgitb.enable()
print("Content-Type: text/html\n")

form = cgi.FieldStorage()
id = form.getvalue("id")

# DB connection
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="electomart_db"
)

cursor = mydb.cursor()

query = f"SELECT * FROM admin WHERE id='{id}'"
cursor.execute(query)
data = cursor.fetchone()


print(f"""
<form method="post" action="Update.py">

    <input type="hidden" name="id" value="{myr[0]}">

    Name:<br>
    <input type="text" name="name" value="{data[1]}"><br><br>

    Email:<br>
    <input type="email" name="email" value="{data[2]}"><br><br>

    Password:<br>
    <input type="text" name="password" value="{data[3]}"><br><br>

    <input type="submit" value="Update">

</form>
""")