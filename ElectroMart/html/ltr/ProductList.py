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

query = """ SELECT * FROM productmaster """
mycursor.execute(query)
myresult = mycursor.fetchall()

tr_html = ''

for x in myresult:
    tr_html += f"""
    <tr>
        <td>
            <a href="ProductDelete.py?id={x[0]}"><i class="fa fa-minus"></i></a>
            <a href="ProductEdit.py?id={x[0]}"><i class="fa fa-pencil"></i></a>
        </td>
        <td>{x[0]}</td>
        <td>{x[1]}</td>
        <td>{x[2]}</td>
        <td>{x[3]}</td>
        <td><img src="Product/{x[0]}/{x[4]}" style="width:100px;"></td>
        <td>{x[5]}</td>

    </tr>
    """

import header

print(f"""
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
                        <h4 class="card-title">Product List</h4>

                        <div class="table-responsive" >
                            <table class="table">
                                <thead>
                                    <tr>
                                        <th>Action</th>
                                        <th>Sr.No</th>
                                        <th>Product Name</th>
                                        <th>Category</th>
                                        <th>Price</th>
                                        <th>Image</th>
                                        <th>Description</th>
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