#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()

#print("Content-Type:text/html\n")

import mysql.connector

form = cgi.FieldStorage()

id = form.getvalue("id")
name = form.getvalue("name")
email = form.getvalue("email")
Address = form.getvalue("Address")
password = form.getvalue("password")
confirmPassword = form.getvalue("confirmPassword")

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="electomart_db"
)

mycursor = mydb.cursor()

query = f"""
UPDATE userresigter
SET 
name='{name}',
email='{email}',
Address='{Address}',
password='{password}',
confirmPassword='{confirmPassword}'
WHERE id='{id}'
"""

mycursor.execute(query)
mydb.commit()

print("""
<script>
alert("Profile Updated Successfully");
location.href="Profile.py?id=""" + id + """";
</script>
""")