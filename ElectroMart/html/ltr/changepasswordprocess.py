#!C:/Python312/python.exe
import cgi
import cgitb
import mysql.connector

cgitb.enable()
print("Content-Type: text/html\n")

form = cgi.FieldStorage()

old_password = form.getvalue("old_password")
new_password = form.getvalue("new_password")
confirm_password = form.getvalue("confirm_password")

# Step 1: Check new = confirm
if new_password != confirm_password:
    print("""
    <script>
    alert("New and Confirm password not match");
    window.location="ChangePassword.py";
    </script>
    """)
    exit()

# Step 2: Get user id from localStorage
print(f"""
<script>
var id = localStorage.getItem("id");

document.write(`
<form id="f" method="post" action="ChangePasswordFinal.py">
<input type="hidden" name="id" value="${{id}}">
<input type="hidden" name="old_password" value="{old_password}">
<input type="hidden" name="new_password" value="{new_password}">
</form>
`);

document.getElementById("f").submit();
</script>
""")