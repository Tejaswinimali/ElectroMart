#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()

print("Content-Type:text/html\n")

print("""
<!DOCTYPE html>
<html lang="en">
  <head>
    <title>ElectroMart</title>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1, shrink-to-fit=no">
    
    <link href="https://fonts.googleapis.com/css?family=Poppins:200,300,400,500,600,700,800&display=swap" rel="stylesheet">

    <link rel="stylesheet" href="css/open-iconic-bootstrap.min.css">
    <link rel="stylesheet" href="css/animate.css">
    
    <link rel="stylesheet" href="css/owl.carousel.min.css">
    <link rel="stylesheet" href="css/owl.theme.default.min.css">
    <link rel="stylesheet" href="css/magnific-popup.css">

    <link rel="stylesheet" href="css/aos.css">
    <link rel="stylesheet" href="css/ionicons.min.css">

    <link rel="stylesheet" href="css/bootstrap-datepicker.css">
    <link rel="stylesheet" href="css/jquery.timepicker.css">
    <link rel="stylesheet" href="css/style.css">

<script src="js/jquery.min.js"></script>

  </head>

  <body class="goto-here">

<!--  TOP BAR (UNCHANGED) -->
<div class="py-1 bg-primary">
  <div class="container">
    <div class="row no-gutters d-flex align-items-start align-items-center px-md-0">
      <div class="col-lg-12 d-block">
        <div class="row d-flex">

          <div class="col-md pr-4 d-flex topper align-items-center">
            <div class="icon mr-2 d-flex justify-content-center align-items-center">
              <span class="icon-phone2"></span>
            </div>
            <span class="text">+ 1235 2355 98</span>
          </div>

          <div class="col-md pr-4 d-flex topper align-items-center">
            <div class="icon mr-2 d-flex justify-content-center align-items-center">
              <span class="icon-paper-plane"></span>
            </div>
            <span class="text">youremail@email.com</span>
          </div>

          <div class="col-md-5 pr-4 d-flex topper align-items-center text-lg-right">
            <span class="text">3-5 Business days delivery & Free Returns</span>
          </div>

        </div>
      </div>
    </div>
  </div>
</div>

<!-- NAVBAR -->
<nav class="navbar navbar-expand-lg navbar-dark bg-dark ftco-navbar-light" id="ftco-navbar">
  <div class="container">
    
    <a class="navbar-brand" href="index.py">
      <img src="images/logo.jpeg" style="height:50px;">
    </a>

    <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#ftco-nav">
      <span class="oi oi-menu"></span> Menu
    </button>

    <div class="collapse navbar-collapse" id="ftco-nav">
      <ul class="navbar-nav ml-auto">

        <li class="nav-item active">
          <a href="index.py" class="nav-link">Home</a>
        </li>

        <li class="nav-item">
          <a href="Category.py" class="nav-link">Category</a>
        </li>
      
        <li class="nav-item">
          <a href="Product.py" class="nav-link">Product</a>
        </li>

        <li class="nav-item">
          <a href="about.py" class="nav-link">About</a>
        </li>

        <li class="nav-item">
          <a href="contact.py" class="nav-link">Contact</a>
        </li>

        <!-- Register -->
        <li class="nav-item" id="registerNav">
          <a href="register.py" class="nav-link">Register</a>
        </li>

        <!-- Login -->
        <li class="nav-item" id="loginNav">
          <a class="nav-link" href="login.py">Login</a>
        </li>

        <!-- Logout -->
        <li class="nav-item" id="logoutNav" style="display:none;">
          <a class="nav-link" href="#" onclick="logout()">Logout</a>
        </li>

        <!-- Profile -->
        <li class="nav-item">
          <a href="Profile.py" class="nav-link">Profile</a>
        </li>

        <!--  MyCart FIXED -->
        <li class="nav-item" id="cartNav" style="display:none;">
          <a href="#" class="nav-link" id="cartLink">Mycart</a>
        </li>

        <!-- USER NAME -->
        <li class="nav-item" id="userNav" style="display:none;">
          <a class="nav-link" id="name"></a>
        </li>

      </ul>
    </div>
  </div>
</nav>

<!-- SCRIPT -->
<script>
document.addEventListener("DOMContentLoaded", function () {

  var name = localStorage.getItem("name");
  var user_id = localStorage.getItem("id");

  if (name && user_id) {
    document.getElementById("name").innerText = name;

    //  Dynamic MyCart
    document.getElementById("cartLink").href = "cartdetail.py?user_id=" + user_id;

    document.getElementById("loginNav").style.display = "none";
    document.getElementById("registerNav").style.display = "none";

    document.getElementById("logoutNav").style.display = "block";
    document.getElementById("userNav").style.display = "block";
    document.getElementById("cartNav").style.display = "block";
  }

});

function logout() {
  localStorage.removeItem("name");
  localStorage.removeItem("id");
  alert("Logged out successfully");
  window.location.href = "index.py";
}
</script>

</body>
</html>
""")