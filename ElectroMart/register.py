#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()
import header

print("""

<div class="container mt-5">
  <div class="row justify-content-center">

    <div class="col-md-6 col-lg-5">

      <div class="p-4 shadow bg-white rounded">
        <h3 class="text-center mb-4">Register</h3>

        <form id="registerForm" action="RegisterBackEnd.py" method="POST">

          <!-- Name -->
          <div class="form-group">
            <label>Full Name</label>
            <input type="text" id="name" name="name" class="form-control" placeholder="Enter your name" required>
          </div>

          <!-- Email -->
          <div class="form-group">
            <label>Email Address</label>
            <input type="email" id="email" name="email" class="form-control" placeholder="Enter your email" required>
          </div>
      
          <!-- Address -->
          <div class="form-group">
            <label> Address</label>
            <input type="text" id="Address" name="Address" class="form-control" placeholder="Enter your Address" required>
          </div>

          <!-- Password -->
          <div class="form-group">
            <label>Password</label>
            <input type="password" id="password" name="password" class="form-control" placeholder="Enter password" required>
          </div>

          <!-- Confirm Password -->
          <div class="form-group">
            <label>Confirm Password</label>
            <input type="password" id="confirmPassword" name="confirmPassword" class="form-control" placeholder="Confirm password" required>
          </div>

          <!-- Error -->
          <p id="regError" class="text-danger text-center" style="display:none;"></p>

          <!-- Button -->
          <button type="submit" class="btn btn-success btn-block"style="background-color:#1F77B4 !important";>Register</button>

        </form>

        <p class="text-center mt-3">
          Already have an account? <a href="login.py"style="color:#1F77B4 !important";>Login</a>
        </p>

      </div>

    </div>

  </div>
</div>

""")

import footer
