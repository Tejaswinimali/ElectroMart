#!C:\Python312\python.exe
import cgi
import cgitb
import mysql.connector

cgitb.enable()
print("Content-Type: text/html\n")

form = cgi.FieldStorage()
id = form.getvalue('id')

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="electomart_db"
)

mycursor = mydb.cursor()

query = f"SELECT * FROM categorymaster WHERE id={id}"
mycursor.execute(query)
myresult = mycursor.fetchone()

import header

print(f"""
<div class="page-wrapper">

    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Category Edit</h4>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-body">
                        <h4 class="card-title">Category Edit Form</h4>

                        <form class="m-t-30" action="CategoryUpdate.py" method="POST">

                            <div class="form-group">
                                <label>Id</label>
                                <input type="text" class="form-control" name="id" value="{myresult[0]}">
                            </div>

                            <div class="form-group">
                                <label>Category Name</label>
                                <input type="text" class="form-control" name="CategoryName" value="{myresult[1]}">
                            </div>

                            <div class="form-group">
                                <label>Description</label>
                                <input type="text" class="form-control" name="Description" value="{myresult[2]}">
                            </div>

                            <button type="submit" class="btn btn-primary">Update</button>

                        </form>

                    </div>
                </div>
            </div>
        </div>
    </div>

</div>
""")

import footer