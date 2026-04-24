#!C:/Python312/python.exe
import cgi
import cgitb
import mysql.connector
import os
import time   

cgitb.enable()
print("Content-Type:text/html\n")

form = cgi.FieldStorage()

ProductName = form.getvalue('ProductName')
Category = form.getvalue('Category')
Price = form.getvalue('Price')
Description = form.getvalue('Description')
fi = form["Image"]
fn = os.path.splitext(fi.filename)

# unique file name
uploadFileName = str(int(time.time())) + fn[1]

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="electomart_db"
)

mycursor = mydb.cursor()

query = f"""INSERT INTO productmaster
(ProductName, Category, Price, Image, Description)
VALUES
('{ProductName}', '{Category}', '{Price}', '{uploadFileName}', '{Description}')"""

mycursor.execute(query)
mydb.commit()

# -------- GET LAST ID --------
prod_id = mycursor.lastrowid

# -------- CREATE FOLDER --------
upload_dir = f"Product/{prod_id}"
os.makedirs(upload_dir, exist_ok=True)

# -------- SAVE IMAGE --------
file_path = os.path.join(upload_dir, uploadFileName)

with open(file_path, 'wb') as f:
    f.write(fi.file.read())

print(f'''
<script>
alert("Product Added Successfully");
location.href="ProductList.py";
</script>
''')