#!C:\Python312\python.exe
import cgi
import cgitb
import mysql.connector

cgitb.enable()
print("Content-Type: text/html\n")

form = cgi.FieldStorage()
id = form.getvalue('id')

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="electomart_db"
)

mycursor = mydb.cursor()

query = f"""DELETE FROM CategoryMaster WHERE id={id}"""
mycursor.execute(query)
mydb.commit()

print(f'''
<script>
alert("Category Deleted Successfully");
location.href="CategoryList.py";
</script>
''')