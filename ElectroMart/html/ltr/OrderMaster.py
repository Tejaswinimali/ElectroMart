#!C:\Python312\python.exe
import cgi
import cgitb
cgitb.enable()

import header

print("""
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
                        <h4 class="card-title">Order Form</h4>

                        <form class="m-t-30" action="OrderBackEnd.py" method="POST">

                            <div class="form-group">
                                <label>Customer Name</label>
                                <input type="text" class="form-control" name="CustomerName" placeholder="Enter Customer Name">
                            </div>

                            <div class="form-group">
                                <label>Product Name</label>
                                <input type="text" class="form-control" name="ProductName" placeholder="Enter Product Name">
                            </div>

                            <div class="form-group">
                                <label>Quantity</label>
                                <input type="text" class="form-control" name="Quantity" placeholder="Enter Quantity">
                            </div>

                            <div class="form-group">
                                <label>Total Amount</label>
                                <input type="text" class="form-control" name="TotalAmount" placeholder="Enter Total Amount">
                            </div>

                            <div class="form-group">
                                <label>Address</label>
                                <input type="text" class="form-control" name="Address" placeholder="Enter Address">
                            </div>

                            <div class="form-group">
                                <label>Status</label>
                                <select class="form-control" name="Status">
                                    <option>Pending</option>
                                    <option>Shipped</option>
                                    <option>Delivered</option>
                                </select>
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