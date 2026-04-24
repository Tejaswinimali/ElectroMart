#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()

import header

# ---------- DB CONNECTION ----------
import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="electomart_db"
)

mycursor = mydb.cursor()

query = "SELECT * FROM productmaster"
mycursor.execute(query)
myresult = mycursor.fetchall()

# ---------- PRODUCT HTML ----------
tr_html = ''

for x in myresult:
    tr_html += f"""
    <div class="col-md-6 col-lg-3 ftco-animate">
      <div class="product">
        <a href="#" class="img-prod">
          <img class="img-fluid" src="html/ltr/Product/{x[0]}/{x[4]}" style="height:250px;width:150%; object-fit:cover;">
        </a>

        <div class="text py-3 pb-4 px-3 text-center">
          <h3><a href="#">{x[1]}</a></h3>

          <div class="d-flex">
            <div class="pricing" style="visibility: visible !important;opacity: 1 !important;">
              <p class="price" style="color:#1F77B4 !important"><span>{x[3]}</span></p>

              <a href="ProductDetails.py?id={x[0]}">
              </a>

            </div>
          </div>

        </div>
      </div>
    </div>
    """

# ---------- MAIN HTML ----------
print(f"""
<section id="home-section" class="hero">
  <div class="home-slider owl-carousel">

    <div class="slider-item" style="background-image: url(images/L2.jpg);">
      <div class="overlay"></div>
      <div class="container">
        <div class="row slider-text justify-content-center align-items-center">
          <div class="col-md-12 text-center">
            <h1 class="mb-2">Latest Gadgets & Smart Devices</h1>
            <h2 class="subheading mb-4">Upgrade your life with cutting-edge technology</h2>
          </div>
        </div>
      </div>
    </div>

    <div class="slider-item" style="background-image: url(images/S1.jpg);">
      <div class="overlay"></div>
      <div class="container">
        <div class="row slider-text justify-content-center align-items-center">
          <div class="col-md-12 text-center">
            <h1 class="mb-2">Top Deals on Electronics</h1>
            <h2 class="subheading mb-4">Best prices on mobiles, laptops & accessories</h2>
          </div>
        </div>
      </div>
    </div>

  </div>
</section>

<section id="product-section" class="ftco-section bg-light">
  <div class="container">

    <div class="row justify-content-center mb-5">
      <div class="col-md-12 text-center">
        <a href="#product-section" style="color: #1F77B4;">Products</a>
        <h2 class="mb-4">Top Electronics Brands</h2>
        <p>Shop from trusted mobile & laptop brands</p>
      </div>
    </div>

    <div class="owl-carousel brand-slider">
      <div class="logo-box"><img src="images/b1.jpeg"></div>
      <div class="logo-box"><img src="images/b2.jpeg"></div>
      <div class="logo-box"><img src="images/b3.jpeg"></div>
      <div class="logo-box"><img src="images/b4.jpeg"></div>
      <div class="logo-box"><img src="images/b5.jpeg"></div>
      <div class="logo-box"><img src="images/b6.jpeg"></div>
      <div class="logo-box"><img src="images/b7.jpeg"></div>
      <div class="logo-box"><img src="images/b8.jpeg"></div>
    </div>

  </div>

<script>
$(document).ready(function(){{
  $('.brand-slider').owlCarousel({{
    loop: true,
    margin: 15,
    nav: false,
    dots: false,
    autoplay: true,
    autoplayTimeout: 2000,
    responsive:{{
      0:{{ items:2 }},
      600:{{ items:3 }},
      1000:{{ items:5 }}
    }}
  }});
}});
</script>
</section>

<section id="categories" class="ftco-section">
  <div class="container">

    <div class="row justify-content-center mb-5 ftco-animate">
      <div class="col-md-8 text-center">
        <span class="subheading text-primary">ElectroMart</span>
        <h2 class="mb-3">Categories</h2>
        <p class="text-muted">Explore the latest mobiles and laptops at the best prices</p>
      </div>
    </div>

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