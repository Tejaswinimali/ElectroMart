#!C:/Python312/python.exe
import cgi
import cgitb
import mysql.connector

cgitb.enable()
print("Content-Type: text/html\n")

form = cgi.FieldStorage()

id = form.getvalue("id")
old_password = form.getvalue("old_password")
new_password = form.getvalue("new_password")

# DB connection
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="sephora_db"
)

cursor = mydb.cursor()

# Step 1: Check old password
query = "SELECT * FROM adminlogin1 WHERE id=%s AND password=%s"
cursor.execute(query, (id, old_password))
result = cursor.fetchone()

if not result:
    print("""
    <script>
    alert("Old password incorrect");
    window.location="ChangePassword.py";
    </script>
    """)
    exit()

# Step 2: Update password
update_query = f"UPDATE adminlogin1 SET Password='{new_password}' WHERE id='{id}'"
cursor.execute(update_query)
mydb.commit()

print("""
<script>
alert("Password Changed Successfully");
window.location="CategoryMaster.py";
</script>
""")