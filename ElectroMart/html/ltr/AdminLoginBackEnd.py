#!C:\Python312\python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type:text/html\n")
form=cgi.FieldStorage()
#print(form)
email=form.getvalue('email')
#print(email)
password=form.getvalue('password')
#print(password)

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="electomart_db"
)
mycursor=mydb.cursor()
query=f""" Select * from adminlogin WHERE email='{email}' AND password='{password}'"""
#print(query)
mycursor.execute(query)
myresult=mycursor.fetchone()
#print(myresult)
if mycursor.rowcount==1:
  print(f'''
<script>
        localStorage.clear();
        localStorage.setItem("id",'{myresult[0]}');
        localStorage.setItem("username",'{myresult[3]}');
alert("AdminLogin Successfully");
location.href="CategoryMaster.py";
</script>
''')
else:
 print(f'''
<script>
alert("AdminLogin UnSuccessfully");
location.href="AdminLogin.py";
</script>
''')