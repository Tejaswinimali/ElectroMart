#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()
import header
import mysql.connector
#print("Content-Type: text/html\n")
form = cgi.FieldStorage()
#print('form')
id = form.getvalue("id")
#print(id)
CategoryName = form.getvalue("CategoryName")
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="electomart_db"
)
mycursor = mydb.cursor()
query=f""" SELECT * from productmaster WHERE Category='{CategoryName}'"""
#print(query)
mycursor.execute(query)
myresult=mycursor.fetchall()
#print(myresult)
tr_html = ''

for x in myresult:
    tr_html += f"""

    <div class="col-md-6 col-lg-3 ftco-animate">
      <div class="product">
        <a href="#" class="img-prod">
          <img class="img-fluid" src="html/ltr/Product/{x[0]}/{x[4]}" style="height:250px; width:100%; object-fit:cover;">
        </a>

        <div class="text py-3 pb-4 px-3 text-center">
          <h3><a href="#">{x[1]}</a></h3>

          <div class="d-flex">
            <div class="pricing">
              <p class="price"style="color:#1F77B4";><span>{x[3]}</span></p>
                <a href="ProductDetails.py?id={x[0]}">
                <button type="button" style="background-color:#1F77B4 !important">Buy Now</button>
            </a>
            </div>
          </div>

        </div>
      </div>
    </div>

"""

print(f"""

<div class="hero-wrap hero-bread" style="background-image: url('images/L2.jpg'); ">
  <div class="container">
    <div class="row no-gutters slider-text align-items-center justify-content-center">
      <div class="col-md-9 ftco-animate text-center">
        <p class="breadcrumbs">
          <span class="mr-2"><a href="index.py">Home</a></span>
          <span>Products</span>
        </p>
        <h1 class="mb-0 bread">All Products</h1>
      </div>
    </div>
  </div>
</div>

<section class="ftco-section">
  <div class="container">
    <div class="row">
      {tr_html}
    </div>
  </div>
</section>

<section class="ftco-section ftco-no-pt ftco-no-pb py-5 bg-light">
  <div class="container py-4">
    <div class="row d-flex justify-content-center py-5">
      <div class="col-md-6">
        <h2 class="mb-0">Subscribe to Electromart</h2>
        <span>Latest mobiles & laptops offers</span>
      </div>
      <div class="col-md-6 d-flex align-items-center">
        <form class="subscribe-form">
          <div class="form-group d-flex">
            <input type="text" class="form-control" placeholder="Enter email">
            <input type="submit" value="Subscribe" class="submit px-3">
          </div>
        </form>
      </div>
    </div>
  </div>
</section>

""")

import footer