#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()
import header
print("""

<!-- CONTACT SECTION -->

   


    <!-- TITLE -->
    <div class="row justify-content-center mb-0">
      <div class="col-md-0 text-center">
        <span class="subheading text-primary">ElectroMart</span>
        <h2 class="mb-0">Contact Us</h2>
        <p class="text-muted">We'd love to hear from you</p>
      </div>
    </div>

    <div class="row">

      <!-- CONTACT FORM -->
      <div class="col-md-7">
        <div class="contact-form p-4 shadow-sm">

          <form id="contactForm">
            <div class="form-group">
              <label>Name</label>
              <input type="text" class="form-control" placeholder="Enter your name" required>
            </div>

            <div class="form-group">
              <label>Email</label>
              <input type="email" class="form-control" placeholder="Enter your email" required>
            </div>

            <div class="form-group">
              <label>Message</label>
              <textarea class="form-control" rows="5" placeholder="Write your message" required></textarea>
            </div>

            <button type="submit" class="btn btn-primary"style="background-color:#1F77B4 !important";border:1px solid #1F77B4;>Send Message</button>
          </form>

        </div>
      </div>

      <!-- CONTACT INFO -->
      <div class="col-md-5">
        <div class="contact-info p-4 shadow-sm">

          <h5>Contact Information</h5>
          <p><strong>Address:</strong> Pune, Maharashtra, India</p>
          <p><strong>Phone:</strong> +91 9022148867</p>
          <p><strong>Email:</strong> support@electromart.com</p>

          <hr>

          <h6>Working Hours</h6>
          <p>Mon - Sat: 10 AM - 8 PM</p>
          <p>Sunday: Closed</p>

        </div>
      </div>

    </div>

  </div>
</section>

<!-- MAP -->
<section class="ftco-section bg-light">
  <div class="container">
    <iframe 
      src="https://maps.google.com/maps?q=pune&t=&z=13&ie=UTF8&iwloc=&output=embed"
      width="100%" height="300" style="border:0;">
    </iframe>
  </div>
</section>

<!-- SIMPLE JS ALERT -->
<script>
document.getElementById("contactForm").addEventListener("submit", function(e) {
  e.preventDefault();
  alert("Message sent successfully!");
});
</script>
<!-----contact STARTS----->
""")
import footer