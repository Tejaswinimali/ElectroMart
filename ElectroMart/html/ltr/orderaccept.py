#!C:/Python312/python.exe
import cgi 
import cgitb 
cgitb.enable() 
print("Content-Type: text/html\n")
import mysql.connector
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  
    database="electomart_db")
mycursor=mydb.cursor()
form = cgi.FieldStorage()
order_id = form.getvalue("id")
query =f"""UPDATE ordermaster SET status = 1 WHERE id ={order_id}"""
mycursor.execute(query)
mydb.commit()
print(f'''
    <script>alert("Order Accepted Successfully!");
    location.href="orderlist.py";
    </script>''')