#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()

import header
import mysql.connector
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="electomart_db")
mycursor = mydb.cursor()
query=f"""SELECT  CategoryName FROM categorymaster"""
mycursor.execute(query)
myresult = mycursor.fetchall()
options_html = '<option value="">Select Category</option>\n'
for row in myresult:
    Category = row[0]   # get actual value from tuple
    options_html += f'<option value="{Category}">{Category}</option>\n'
print("""
      
<div class="page-wrapper">

    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Product Master</h4>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-body">
                        <h4 class="card-title">Product Form</h4>
                        <h6 class="card-subtitle"> All with bootstrap element classies </h6>

                        <form class="m-t-30" action="ProductBackEnd.py" method="POST" enctype="multipart/form-data">

                            <div class="form-group">
                                <label>Product Name</label>
                                <input type="text" class="form-control" name="ProductName" placeholder="Enter Product Name">
                            </div>
""")
print(f"""
<div class="form-group">
                                <label>Category</label>
                                <select name="Category" id="Category" class="form-control">
                                     {options_html}
                                    </select>
                            </div>
""")
print(f"""
                            <div class="form-group">
                                <label>Price</label>
                                <input type="text" class="form-control" name="Price" placeholder="Enter Price">
                            </div>

                            <div class="form-group">
                                <label>Image</label>
                                <input type="file" class="form-control" name="Image">
                            </div>

                            <div class="form-group">
                                <label>Description</label>
                                <input type="text" class="form-control" name="Description" placeholder="Enter Description">
                            </div>

                            <button type="submit" class="btn btn-primary">Submit</button>

                        </form>

                    </div>
                </div>
            </div>
        </div>
    </div>

</div>
""")

import footer