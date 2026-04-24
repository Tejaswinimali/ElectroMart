#!C:\Python312\python.exe
import cgi
import cgitb
import mysql.connector
import os

cgitb.enable()
print("Content-Type: text/html\n")

form = cgi.FieldStorage()

id = form.getvalue('id')
ProductName = form.getvalue('ProductName')
Category = form.getvalue('Category')
Price = form.getvalue('Price')
Description = form.getvalue('Description')



mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="electomart_db"
)

mycursor = mydb.cursor()

query = f""" 
UPDATE productmaster
SET ProductName='{ProductName}', 
    Category='{Category}', 
    Price='{Price}', 
    Description='{Description}'
WHERE id='{id}'
"""

mycursor.execute(query)
mydb.commit()

print(f'''
<script>
alert("Product Updated Successfully");
location.href="ProductList.py";
</script>
''')