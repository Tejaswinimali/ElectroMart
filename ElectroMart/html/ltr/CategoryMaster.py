#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()

print("Content-Type:text/html\n")

import header
import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="electomart_db"
)

mycursor = mydb.cursor()

# Fetch categories
query = """SELECT CategoryName FROM categorymaster"""
mycursor.execute(query)
myresult = mycursor.fetchall()

# Create dropdown options
options_html = '<option value="">Select Category</option>\n'

for row in myresult:
    Category = row[0]
    options_html += f'<option value="{Category}">{Category}</option>\n'

print(f"""
<div class="page-wrapper">

    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Category Master</h4>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-body">
                        <h4 class="card-title">Category Form</h4>
                        <h6 class="card-subtitle"> All with bootstrap element classies </h6>

                        <form class="m-t-30" action="CategoryBackEnd.py" method="POST" enctype="multipart/form-data">

                            <div class="form-group">
                                <label>Category Name</label>
                                <input type="text" class="form-control" name="CategoryName" placeholder="Enter Category Name">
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