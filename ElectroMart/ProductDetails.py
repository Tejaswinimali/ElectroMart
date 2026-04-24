#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()

#print("Content-Type: text/html\n")
form = cgi.FieldStorage()
id = form.getvalue("id")
import mysql.connector
import header
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="electomart_db"
)
mycursor = mydb.cursor()
query= f"""select *from productmaster where id ={id} """
#print(query)
mycursor.execute(query)
myresult=mycursor.fetchone()
print(f"""
    <section class="ftco-section">
    	<div class="container">
    		<div class="row">
    			<div class="col-lg-6 mb-5 ftco-animate">
    			<a href="html/ltr/Product/{myresult[0]}/{myresult[4]}" class="image-popup">
               <img src="html/ltr/Product/{myresult[0]}/{myresult[4]}" class="img-fluid">
               </a>
    			</div>
    			<div class="col-lg-6 product-details pl-md-5 ftco-animate">
    				<h3>{myresult[1]}</h3>
    				
    				<p class="price"><span>{myresult[3]}</span></p>
    				<p>{myresult[5]}
                    <div class="row mt-4">
							<div class="col-md-6">
					 	<form method="post" action="Addcart.py">
    							<input type="hidden" name="id" value="{myresult[0]}">
                                <input type="hidden" name="ProductName" value="{myresult[1]}">
                                <input type="hidden" name="Price" value="{myresult[3]}">
                                 <input type="hidden" name="Image" value="{myresult[4]}">
    							   <input type="hidden" name="user_id" id="user_id">
                                   
    							<lable>Enter Quantity</lable>
                                <input type="num" name="quantity" id="quantity" required><br><br>
                                <button type="submit"  style="background-color:#1F77B4 !important;color:white;"> Add to Cart </button>
						</form>
		            </div>
			</div>
    	</div>
    	</div>
    
    </section>
    <script>
    var user_id = localStorage.getItem("id");
     
    document.getElementById("user_id").value = user_id;
</script>
""")
import footer