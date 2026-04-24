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
                <h4 class="page-title">Change Password</h4>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="row">
            <div class="col-6">
                <div class="card">
                    <div class="card-body">
                        <h4 class="card-title">Change Password</h4>

                        <form method="post" action="ChangePasswordProcess.py">

                            <div class="form-group">
                                <label>Old Password</label>
                                <input type="password" name="old_password" class="form-control" placeholder="Enter Old Password" required>
                            </div>

                            <div class="form-group">
                                <label>New Password</label>
                                <input type="password" name="new_password" class="form-control" placeholder="Enter New Password" required>
                            </div>

                            <div class="form-group">
                                <label>Confirm Password</label>
                                <input type="password" name="confirm_password" class="form-control" placeholder="Confirm Password" required>
                            </div>

                            <button type="submit" class="btn btn-success">Change Password</button>

                        </form>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
""")

import footer