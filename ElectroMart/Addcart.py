#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()
#import header
print("Content-Type: text/html\n")
form=cgi.FieldStorage()
#print(form)
pro_id=form.getvalue("id")
#print(product_id)
ProductName=form.getvalue("ProductName")
#print(price)
Price=form.getvalue("Price")
quantity=form.getvalue("quantity")
Image=form.getvalue("Image")
user_id = form.getvalue("user_id")
#print(user_id)
import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="electomart_db"
)
mycursor = mydb.cursor()
query=f"""INSERT INTO cart (pro_id,ProductName,Price,quantity,Image,user_id) VALUES('{pro_id}','{ProductName}','{Price}','{quantity}','{Image}','{user_id}')"""
mycursor.execute(query)
mydb.commit()
print(f'''
<script>
alert("Product add to cart Successfully");
location.href="cartdetail.py?user_id={user_id}";
</script>
''')