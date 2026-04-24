#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()

import mysql.connector
import header

form = cgi.FieldStorage()
id = form.getvalue("id")


#  ADD THIS:
if id is None:
    print("""
    <script>
        var id = localStorage.getItem("id");
        if(id){
            window.location.href = "Profile.py?id=" + id;
        }else{
            alert("Please Login First");
            window.location.href = "login.py";
        }
    </script>
    """)
    exit()

# Database Connection
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="electomart_db"
)

mycursor = mydb.cursor()

query = "SELECT * FROM userresigter WHERE id=%s"
mycursor.execute(query, (id,))
data = mycursor.fetchone()

if data is None:
    print("<h2 style='text-align:center;color:red;'>No Profile Found!</h2>")

else:
    print(f"""
    
<div class="container mt-5">
  <div class="row justify-content-center">

    <div class="col-md-6 col-lg-5">

      <div class="p-4 shadow bg-white rounded">
        <h3 class="text-center mb-4">My Profile</h3>

        <form action="ProfileBackEnd.py" method="POST">

          <input type="hidden" name="id" value="{data[0]}">

          <div class="form-group">
            <label>Name</label>
            <input type="text" name="name" class="form-control" value="{data[1]}" required>
          </div>

          <div class="form-group">
            <label>Email</label>
            <input type="email" name="email" class="form-control" value="{data[2]}" required>
          </div>

          <div class="form-group">
            <label>Address</label>
            <input type="text" name="Address" class="form-control" value="{data[3]}" required>
          </div>

          <div class="form-group">
            <label>Password</label>
            <input type="text" name="password" class="form-control" value="{data[4]}" required>
          </div>

          <div class="form-group">
            <label>Confirm Password</label>
            <input type="text" name="confirmPassword" class="form-control" value="{data[5]}" required>
          </div>

          <button type="submit" class="btn btn-primary btn-block"style="background-color:#1F77B4 !important";>
            Update Profile
          </button>

        </form>

      </div>

    </div>

  </div>
</div>

""")

import footer