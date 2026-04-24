#!C:/Python312/python.exe
import cgi 
import cgitb 
cgitb.enable() 
print("Content-Type: text/html\n")

import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  
    database="electomart_db"
)

mycursor = mydb.cursor()

query = """ SELECT * FROM CategoryMaster"""
mycursor.execute(query)
myresult = mycursor.fetchall()

tr_html = ''

for x in myresult:
    tr_html += f"""
    <tr>
        <td>
            <a href="CategoryDelete.py?id={x[0]}"><i class="fa fa-minus"></i></a>
            <a href="CategoryEdit.py?id={x[0]}"><i class="fa fa-pencil"></i></a>
        </td>
        <td>{x[0]}</td>
        <td>{x[1]}</td>
        <td>{x[2]}</td>
        <td><img src="Category/{x[0]}/{x[3]}" height="60" width="60"></td>
    </tr>
    """

import header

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
                        <h4 class="card-title">Category List</h4>

                        <div class="table-responsive">
                            <table class="table">
                                <thead>
                                    <tr>
                                        <th>Action</th>
                                        <th>Sr.No</th>
                                        <th>Category Name</th>
                                        <th>Description</th>
                                        <th>Image</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {tr_html}
                                </tbody>
                            </table>
                        </div>

                    </div>
                </div>
            </div>
        </div>
    </div>

</div>
""")

import footer