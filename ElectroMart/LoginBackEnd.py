#!C:/Python312/python.exe
import cgi 
import cgitb 
import mysql.connector

cgitb.enable() 
print("Content-Type:text/html\n")

form = cgi.FieldStorage()

email = form.getvalue('email')
password = form.getvalue('password')

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  
    database="electomart_db"
)

mycursor = mydb.cursor()

query = "SELECT * FROM userresigter WHERE email=%s AND password=%s"
mycursor.execute(query, (email, password))

myresult = mycursor.fetchone()

if myresult:
    print(f'''
    <script>
      localStorage.clear();
      localStorage.setItem("id", "{myresult[0]}");
      localStorage.setItem("name", "{myresult[1]}");

      alert("Login Successful");

      window.location.href = "Profile.py?id=" + localStorage.getItem("id");
    </script>
    ''')

else:
    print('''
    <script>
      alert("Login UnSuccessful");
      window.location.href = "login.py";
    </script>
    ''')