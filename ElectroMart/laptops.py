#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()
import header
print("""

<h2 class="text-center mt-4">Latest Laptops</h2>

<!-- FILTER BUTTONS -->
<div class="text-center mt-3">
  <button class="btn btn-outline-dark m-1 filter-btn active" onclick="filterProducts('all', this)">All</button>
  <button class="btn btn-outline-dark m-1 filter-btn" onclick="filterProducts('hp', this)">HP</button>
  <button class="btn btn-outline-dark m-1 filter-btn" onclick="filterProducts('dell', this)">Dell</button>
  <button class="btn btn-outline-dark m-1 filter-btn" onclick="filterProducts('lenovo', this)">Lenovo</button>
  <button class="btn btn-outline-dark m-1 filter-btn" onclick="filterProducts('asus', this)">Asus</button>
</div>

<!-- CARDS -->
<div class="container mt-4">
  <div class="row">

    <!-- 1 HP -->
    <div class="col-md-3 mb-4 product hp">
      <div class="card">
        <img src="images/hp1.jpg">
        <div class="card-body text-center">
          <h5>HP Pavilion</h5>
          <p class="text-success">$55,999</p>
        </div>
      </div>
    </div>

    <!-- 2 Dell -->
    <div class="col-md-3 mb-4 product dell">
      <div class="card">
        <img src="images/dell1.jpg">
        <div class="card-body text-center">
          <h5>Dell Inspiron</h5>
          <p class="text-success">$62,999</p>
        </div>
      </div>
    </div>

    <!-- 3 Lenovo -->
    <div class="col-md-3 mb-4 product lenovo">
      <div class="card">
        <img src="images/lenovo1.jpg">
        <div class="card-body text-center">
          <h5>Lenovo IdeaPad</h5>
          <p class="text-success">$48,999</p>
        </div>
      </div>
    </div>

    <!-- 4 Asus -->
    <div class="col-md-3 mb-4 product asus">
      <div class="card">
        <img src="images/asus1.jpg">
        <div class="card-body text-center">
          <h5>Asus VivoBook</h5>
          <p class="text-success">$52,999</p>
        </div>
      </div>
    </div>

    <!-- 5 HP -->
    <div class="col-md-3 mb-4 product hp">
      <div class="card">
        <img src="images/hp2.jpg">
        <div class="card-body text-center">
          <h5>HP Victus</h5>
          <p class="text-success">$75,999</p>
        </div>
      </div>
    </div>

    <!-- 6 Dell -->
    <div class="col-md-3 mb-4 product dell">
      <div class="card">
        <img src="images/dell2.jpg">
        <div class="card-body text-center">
          <h5>Dell XPS</h5>
          <p class="text-success">$1,25,999</p>
        </div>
      </div>
    </div>

    <!-- 7 Lenovo -->
    <div class="col-md-3 mb-4 product lenovo">
      <div class="card">
        <img src="images/lenovo2.jpg">
        <div class="card-body text-center">
          <h5>Lenovo Legion</h5>
          <p class="text-success">$95,999</p>
        </div>
      </div>
    </div>

    <!-- 8 Asus -->
    <div class="col-md-3 mb-4 product asus">
      <div class="card">
        <img src="images/asus2.jpg">
        <div class="card-body text-center">
          <h5>Asus ROG</h5>
          <p class="text-success">$1,10,999</p>
        </div>
      </div>
    </div>

    <!-- 9 Dell -->
    <div class="col-md-3 mb-4 product dell">
      <div class="card">
        <img src="images/dell3.jpg">
        <div class="card-body text-center">
          <h5>Dell Latitude</h5>
          <p class="text-success">$70,999</p>
        </div>
      </div>
    </div>

    <!-- 10 HP -->
    <div class="col-md-3 mb-4 product hp">
      <div class="card">
        <img src="images/hp3.jpg">
        <div class="card-body text-center">
          <h5>HP Envy</h5>
          <p class="text-success">$88,999</p>
        </div>
      </div>
    </div>

  </div>
</div>

<!-- JS FILTER -->
<script>
function filterProducts(category, btn) {
  let products = document.querySelectorAll('.product');
  let buttons = document.querySelectorAll('.filter-btn');

  buttons.forEach(b => b.classList.remove('active'));
  btn.classList.add('active');

  products.forEach(item => {
    if (category === 'all' || item.classList.contains(category)) {
      item.style.display = "block";
    } else {
      item.style.display = "none";
    }
  });
}
</script>
""")
import footer