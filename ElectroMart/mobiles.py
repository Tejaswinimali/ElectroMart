#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()
import header
print("""
<h2 class="text-center mt-4">Latest Mobiles</h2>
<!-- FILTER BUTTONS -->
<div class="text-center mt-3">
  <button class="btn btn-outline-dark m-1 filter-btn active" onclick="filterProducts('all', this)">All</button>
  <button class="btn btn-outline-dark m-1 filter-btn" onclick="filterProducts('iphone', this)">iPhone</button>
  <button class="btn btn-outline-dark m-1 filter-btn" onclick="filterProducts('samsung', this)">Samsung</button>
  <button class="btn btn-outline-dark m-1 filter-btn" onclick="filterProducts('oppo', this)">Oppo</button>
  <button class="btn btn-outline-dark m-1 filter-btn" onclick="filterProducts('realme', this)">Realme</button>
</div>

<!-- CARDS -->
<div class="container mt-4">
  <div class="row">

    <!-- 1 iPhone -->
    <div class="col-md-3 mb-4 product iphone">
      <div class="card">
        <img src="images/iphone14.jpg">
        <div class="card-body text-center">
          <h5>iPhone 14</h5>
          <p class="text-success">$79,999</p>
        </div>
      </div>
    </div>

    <!-- 2 Samsung -->
    <div class="col-md-3 mb-4 product samsung">
      <div class="card">
        <img src="images/s23.jpg">
        <div class="card-body text-center">
          <h5>Samsung S23</h5>
          <p class="text-success">$74,999</p>
        </div>
      </div>
    </div>

    <!-- 3 Oppo -->
    <div class="col-md-3 mb-4 product oppo">
      <div class="card">
        <img src="images/oppo.jpg">
        <div class="card-body text-center">
          <h5>Oppo Reno 8</h5>
          <p class="text-success">$27,999</p>
        </div>
      </div>
    </div>

    <!-- 4 Realme -->
    <div class="col-md-3 mb-4 product realme">
      <div class="card">
        <img src="images/realme.jpg">
        <div class="card-body text-center">
          <h5>Realme GT</h5>
          <p class="text-success">$32,999</p>
        </div>
      </div>
    </div>

    <!-- 5 iPhone -->
    <div class="col-md-3 mb-4 product iphone">
      <div class="card">
        <img src="images/iphone13.jpg">
        <div class="card-body text-center">
          <h5>iPhone 13</h5>
          <p class="text-success">$69,999</p>
        </div>
      </div>
    </div>

    <!-- 6 Samsung -->
    <div class="col-md-3 mb-4 product samsung">
      <div class="card">
        <img src="images/s22.jpg">
        <div class="card-body text-center">
          <h5>Samsung S22</h5>
          <p class="text-success">$64,999</p>
        </div>
      </div>
    </div>

    <!-- 7 Oppo -->
    <div class="col-md-3 mb-4 product oppo">
      <div class="card">
        <img src="images/oppo2.jpg">
        <div class="card-body text-center">
          <h5>Oppo F21</h5>
          <p class="text-success">$22,999</p>
        </div>
      </div>
    </div>

    <!-- 8 Realme -->
    <div class="col-md-3 mb-4 product realme">
      <div class="card">
        <img src="images/realme2.jpg">
        <div class="card-body text-center">
          <h5>Realme Narzo</h5>
          <p class="text-success">$15,999</p>
        </div>
      </div>
    </div>

    <!-- 9 Samsung -->
    <div class="col-md-3 mb-4 product samsung">
      <div class="card">
        <img src="images/samsungA.jpg">
        <div class="card-body text-center">
          <h5>Samsung A54</h5>
          <p class="text-success">$38,999</p>
        </div>
      </div>
    </div>

    <!-- 10 iPhone -->
    <div class="col-md-3 mb-4 product iphone">
      <div class="card">
        <img src="images/iphone12.jpg">
        <div class="card-body text-center">
          <h5>iPhone 12</h5>
          <p class="text-success">$59,999</p>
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

  // active button
  buttons.forEach(b => b.classList.remove('active'));
  btn.classList.add('active');

  // filter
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