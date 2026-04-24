#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type: text/html\n")

import mysql.connector

form = cgi.FieldStorage()

id = form.getvalue('id')
CategoryName = form.getvalue('CategoryName')
Description = form.getvalue('Description')

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="electomart_db"
)

mycursor = mydb.cursor()

query = f""" 
UPDATE categorymaster
SET CategoryName='{CategoryName}', Description='{Description}' 
WHERE id='{id}'
"""

mycursor.execute(query)
mydb.commit()

print(f'''
<script>
alert("Category Updated Successfully");
location.href="CategoryList.py";
</script>
''')