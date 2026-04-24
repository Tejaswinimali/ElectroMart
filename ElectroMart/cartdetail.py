#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()
import header
import mysql.connector
#print("Content-Type: text/html\n")
form=cgi.FieldStorage()
user_id = form.getvalue("user_id")
#print(user_id)
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="electomart_db"
)
mycursor=mydb.cursor()
query=f"""SELECT * FROM cart where user_id='{user_id}'"""
#print(query)
mycursor.execute(query)
myresult=mycursor.fetchall()
#print(myresult)
tr_html=''
grand_total = 0
for x in myresult:
    price = float(x[4])
    quantity = int(x[5])
    total = price * quantity
    grand_total += total
    tr_html+= f"""
     <tr class="text-center">
			<td class="total"><img src="html/ltr/Product/{x[1]}/{x[6]}" style="width:150px"></td>
            <td>{x[3]}</td>
            <td>{x[4]}</td>
            <td>{x[5]}</td>
            <td>{total}</td>
            
	 </tr>
	"""
print(f"""
<section class="ftco-section ftco-cart">
			<div class="container">
				<div class="row">
    			<div class="col-md-12 ftco-animate">
    				<div class="cart-list">
	    				<table class="table">
						    <thead class="thead-primary">
						      <tr class="text-center">
						       <th>Product Image </th>
						        <th>Product Name</th>
						        <th>Price</th>
						        <th>Quantity</th>
						        <th>Amount</th>
						      </tr>
						    </thead>
						    <tbody>
						     {tr_html}

						       
						    </tbody>
						  </table>
					  </div>
    			</div>
    		</div>
    		<div class="row justify-content-end">
    			 
	            
    			<div class="col-lg-4 mt-5 cart-wrap ftco-animate">
    				<div class="cart-total mb-3">
    					<h3>Cart Totals</h3>
    					<p class="d-flex">
    						<span>Total Amount</span>
    						<span>{grand_total}</span>
    					</p>
    					 
    					 
    				</div>
    				<p><a href="checkout.py?user_id={user_id}" class="btn btn-primary py-3 px-4">Proceed to Checkout</a></p>
    			</div>
    		</div>
			</div>
		</section>
""")
import footer