#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()
import mysql.connector

print("Content-Type: text/html\n")

form = cgi.FieldStorage()
user_id = form.getvalue("user_id")

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="electomart_db"
)

mycursor = mydb.cursor()

# Get cart items
query = f"SELECT * FROM cart WHERE user_id={user_id}"
mycursor.execute(query)
myresults = mycursor.fetchall()

grand_total = 0

# Step 1: Calculate total of all items
for x in myresults:
    Price = float(x[4])
    quantity = int(x[5])
    grand_total += Price * quantity

# Step 2: Insert into ordermaster
query = f"INSERT INTO ordermaster(user_id,total) VALUES('{user_id}','{grand_total}')"
mycursor.execute(query)
order_id = mycursor.lastrowid

# Step 3: Insert ALL items into orderitems
for x in myresults:
    product_id = x[1]
    ProductName = x[3]
    Price = float(x[4])
    quantity = int(x[5])
    total = Price * quantity
    Image = x[6]

    query1 = f"""
    INSERT INTO orderitems 
    (order_id, product_id, ProductName, Price, quantity, total, Image)
    VALUES ('{order_id}','{product_id}','{ProductName}','{Price}','{quantity}','{total}','{Image}')
    """
    mycursor.execute(query1)

# Step 4: Delete cart
delete_query = f"DELETE FROM cart WHERE user_id={user_id}"
mycursor.execute(delete_query)

mydb.commit()

print("""
<script>
alert("Order Placed Successfully");
location.href="Product.py";
</script>
""")