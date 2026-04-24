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

query=""" 
SELECT ordermaster.id AS order_id,
    ordermaster.user_id,
    ordermaster.total AS order_total,
    ordermaster.status,
    orderitems.product_id,
    orderitems.ProductName,
    orderitems.Price,
    orderitems.quantity,
    orderitems.total AS item_total
FROM ordermaster 
JOIN orderitems 
ON ordermaster.id = orderitems.order_id 
ORDER BY ordermaster.id DESC
"""

mycursor.execute(query)

#  FIXED (this was missing)
myresult = mycursor.fetchall()

tr_html = ''

for x in myresult:
    order_id = x[0]
    status = x[3]

    if status == 0:
        button = f'<a href="orderaccept.py?id={order_id}"><button>Order Pending</button></a>'
    else:
        button = '<button style="background-color:green;color:white;">Order Accepted</button>'

    tr_html += f"""
    <tr>
        <td>{button}</td>
        <td>{order_id}</td>
        <td>{x[5]}</td>   <!-- Product Name -->
        <td>{x[6]}</td>   <!-- Price -->
        <td>{x[7]}</td>   <!-- Quantity -->
        <td>{x[8]}</td>   <!-- Total -->
    </tr>
    """

import header
print(f"""

<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Order Master</h4>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-body">

                        <h4 class="card-title">Order List</h4>

                        <div class="table-responsive">
                            <table class="table">
                                <thead>
                                    <tr>
                                        <th>Action</th>
                                        <th>Sr.No</th>
                                        <th>Product Name</th>
                                        <th>Price</th>
                                        <th>Quantity</th>
                                        <th>Total Amount</th>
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