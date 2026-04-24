#!C:/Python312/python.exe
import cgi 
import cgitb 
import mysql.connector
import os
import time

cgitb.enable() 
print("Content-Type:text/html\n")

form = cgi.FieldStorage()

CategoryName = form.getvalue('CategoryName')                                 
Description = form.getvalue('Description')

# -------- IMAGE --------
if "Image" in form and form["Image"].filename:
    fi = form["Image"]
    fn = os.path.splitext(fi.filename)
    uploadFileName = str(int(time.time())) + fn[1]
else:
    uploadFileName = ""

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  
    database="electomart_db"
)

mycursor = mydb.cursor()

query = """
INSERT INTO categorymaster
(CategoryName, Description, Image)
VALUES (%s, %s, %s)
"""

values = (CategoryName, Description, uploadFileName)

mycursor.execute(query, values)
mydb.commit()

# -------- GET LAST ID --------
cat_id = mycursor.lastrowid

# -------- CREATE FOLDER --------
upload_dir = f"Category/{cat_id}"
os.makedirs(upload_dir, exist_ok=True)

# -------- SAVE IMAGE --------
if uploadFileName != "":
    file_path = os.path.join(upload_dir, uploadFileName)
    with open(file_path, 'wb') as f:
        f.write(fi.file.read())

print(f'''
<script>
alert("Category Added Successfully");
location.href="CategoryList.py";
</script>
''')