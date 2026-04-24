#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()
import header
print("""

<!-- ABOUT -->
<section class="ftco-section bg-light">
  <div class="container">
    <div class="row align-items-center">

      <!-- IMAGE (LEFT SIDE) -->
      <div class="col-md-6">
        <img src="\ElectroMart\ElectroMart\images\ElectoMart tech deals and gadgets.jpg";
             style="width:100%; height:300px; object-fit:cover; border-radius:5px;margin-right:45px;">
      </div>

      <!-- CONTENT (RIGHT SIDE) -->
      <div class="col-md-6 py-5">
        <h2 class="mb-4">Welcome to ElectroMart</h2>

        <p>
          ElectroMart is your trusted destination for the latest mobiles, laptops, and electronic gadgets. 
          We bring you top brands like Apple, Samsung, Dell, HP, Lenovo, and more at the best prices.
        </p>

        <p>
          Our mission is to make technology accessible, affordable, and reliable for everyone. 
          Whether you're upgrading your smartphone or buying a new laptop, ElectroMart ensures quality and value.
        </p>

        <p>
          <a href="Category.py" class="btn btn-primary"style="background-color:#1F77B4 !important";border:1px solid #1F77B4; >Shop Now</a>
        </p>
      </div>

    </div>
  </div>
</section>
""")
import footer