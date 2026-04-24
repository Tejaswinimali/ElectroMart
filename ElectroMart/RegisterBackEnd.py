#!C:/Python312/python.exe
import cgi 
import cgitb 
import mysql.connector                  

cgitb.enable() 
print("Content-Type:text/html\n")

form = cgi.FieldStorage()

name = form.getvalue('name')
email = form.getvalue('email')
Address = form.getvalue('Address')
password = form.getvalue('password')
confirmPassword = form.getvalue('confirmPassword')

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  
    database="electomart_db"
)

mycursor = mydb.cursor()

query = f""" Insert Into userresigter(name,email,Address,password,confirmPassword) VALUES 
('{name}','{email}','{Address}','{password}','{confirmPassword}')"""
#print(query)
mycursor.execute(query)
mydb.commit()

print(f'''
 <script>alert("Registered Successfully");
 location.href="login.py";
 </script>
''')