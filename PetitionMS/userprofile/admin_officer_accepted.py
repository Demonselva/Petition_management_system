#!C:/Users/selva/AppData/Local/Programs/Python/Python311/python.exe
import datetime
import random
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

print("Content-type:text/html\r\n\r\n")

import pymysql
import cgi
import cgitb

cgitb.enable()

# Database connection
con = pymysql.connect(host="localhost", user="root", password="", database="petitionms")
cur = con.cursor()


def generate_password():
    chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789@#"
    return "".join(random.sample(chars, 8))


# Function to send email
def send_email(to_email, username, password):
    sender_email = "demonselva.doc@gmail.com"
    sender_password = "cnyi dizv liby rlne"

    subject = "Officer  Account Approved"
    body = f"""Hello {username},

Your registration has been approved.

Login Credentials:
Username: {username}
Password: {password}

Please change your password after logging in.

Best Regards,
Eternawood Team"""

    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, to_email, msg.as_string())
        server.quit()
        return True
    except Exception as e:
        print(f"<p>Email failed: {e}</p>")
        return False


# Get form data
form = cgi.FieldStorage()
action = form.getvalue("action")
officer_id = form.getvalue("id")

if action and officer_id:
    officer_id = int(officer_id)  # Ensure ID is an integer

    if action == "accept":
        password = generate_password()

        query = "UPDATE officials SET verification_status ='verified', password=%s WHERE officer_id=%s"
        cur.execute(query, (password, officer_id))
        con.commit()

        cur.execute("SELECT email, full_name FROM officials WHERE officer_id=%s", (officer_id,))
        result = cur.fetchone()

        if result:
            email, full_name = result
            if send_email(email, full_name, password):
                print(
                    "<script>alert('officer approved and email sent!');window.location.href='admin_officer_view.py';</script>")
            else:
                print("<script>alert('Failed to send email.');window.location.href='admin_dashboard.py';</script>")

    elif action == "block":
        query = "UPDATE officials  SET verification_status='rejected' WHERE officer_id=%s"
        cur.execute(query, (officer_id,))
        con.commit()
        print("<script>alert('officer blocked.');window.location.href='admin_dashboard.py';</script>")

# Fetch shopkeeper details
cur.execute("SELECT * FROM officials WHERE verification_status ='Pending'")
pending_officer = cur.fetchall()

cur.execute("SELECT * FROM officials WHERE verification_status ='verified'")
accepted_officer = cur.fetchall()

# HTML content
print("""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CivicAI | Admin</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">

<!-- jQuery library -->
<script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>

<!-- Popper JS -->
<script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>

<!-- Latest compiled JavaScript -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.bundle.min.js"></script>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">

    <style>
        body {
            height: fit-content;
        }
        .dashboard-container {
            display: flex;
            height: 100vh;
            transition: margin-left 0.3s;
        }
        .sidebar {
            width: 250px;
            background: #343a40;
            color: white;
            padding: 20px;
            position: absolute;
            top: 56px;
            left: -250px;
            height: calc(100vh - 56px);
            transition: left 0.3s;
        }
        .sidebar.active {
            left: 0;
        }
        .content {
            flex-grow: 1;
            padding: 20px;
            transition: margin-left 0.3s;
        }
        .content.shifted {
            margin-left: 250px;
        }
        #profile-icon:hover{
            border:5px solid black;
            }
            h2 {
font-size: 2.5rem; /* Larger font size */
font-weight: bold; /* Make it bold */
text-transform: uppercase; /* Uppercase for a premium look */
color: #343a40; /* Elegant wood-like color */
text-align: center; /* Center align */
letter-spacing: 2px; /* Increase spacing between letters */
padding: 10px 20px;
background: linear-gradient(to right, #8B4513, #D2691E); /* Gradient effect */
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
position: relative; /* For decorative elements */
}

/* Optional: Add a stylish underline effect */
h2::after {
content: "";
display: block;
width: 100px;
height: 4px;
background-color: #8B4513;
margin: 10px auto 0;
border-radius: 2px;
}
@media (max-width: 768px) {
    .table-responsive {
        overflow-x: auto;
    }

    .table thead {
        display: none; /* Hide table headers on small screens */
    }

    .table, .table tbody, .table tr, .table td {
        display: block;
        width: 100%;
    }

    .table tr {
        margin-bottom: 10px;
        border: 1px solid #ddd;
        padding: 10px;
        background: #f8f9fa;
        border-radius: 5px;
    }

    .table td {
        text-align: right;
        position: relative;
        padding-left: 50%;
        padding-right: 10px;
    }

    .table td::before {
        content: attr(data-label); /* Display column name */
        position: absolute;
        left: 10px;
        width: 50%;
        padding-right: 10px;
        font-weight: bold;
        text-align: left;
        color: #333;
    }

    .table td:last-child {
        text-align: center;
    }
}
    .table-container {
        background: #ffffff;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0px 4px 10px rgba(0, 0, 0, 0.1);
    }

    .table thead {
        background-color: #007bff;
        color: white;
        text-align: center;
    }

    .table th, .table td {
        vertical-align: middle;
        text-align: center;
        padding: 12px;
    }

    .table-striped tbody tr:nth-of-type(odd) {
        background-color: #f9f9f9;
    }

    .table-hover tbody tr:hover {
        background-color: #e3f2fd;
    }

    .btn-action {
        border-radius: 8px;
        padding: 6px 12px;
        font-size: 14px;
    }

    .btn-approve {
        background-color: #28a745;
        color: white;
        border: none;
    }

    .btn-reject {
        background-color: #dc3545;
        color: white;
        border: none;
    }

    .btn-view {
        background-color: #17a2b8;
        color: white;
        border: none;
    }

    .btn-action:hover {
        opacity: 0.8;
    }
    </style>
    <script>
        document.addEventListener("DOMContentLoaded", function() {
            const profileIcon = document.getElementById("profile-icon");
            const sidebar = document.querySelector(".sidebar");
            const content = document.querySelector(".content");

            // Toggle sidebar visibility on profile icon click
            profileIcon.addEventListener("click", function() {
                sidebar.classList.toggle("active");
                content.classList.toggle("shifted");
            });

            // Close sidebar if clicked outside
            document.addEventListener("click", function(event) {
                if (!event.target.closest("#profile-icon, .sidebar")) {
                    sidebar.classList.remove("active");
                    content.classList.remove("shifted");
                }
            });
        });
    </script>
</head>
<body>
    <nav class="navbar navbar-dark bg-dark">
        <div class="d-flex align-items-center">
            <img src="./homepage/adminlogo.avif" id="profile-icon" class="rounded-circle mr-2" width="40" height="40" style="cursor: pointer;">
            <a class="text-white"  href="./admin_dashboard.py">Admin</a>
        </div>
        <a href="./homepage.py" class="btn btn-danger">Logout</a>
    </nav>
    <div class="dashboard-container">
        <div class="sidebar">
            <ul class="nav flex-column">
                <li class="nav-item dropdown">
                    <a class="nav-link text-white dropdown-toggle" href="#" id="manageShopkeepers" data-toggle="dropdown" aria-haspopup="true" aria-expanded="false">Manage officer</a>
                    <div class="dropdown-menu" aria-labelledby="manageShopkeepers">
                        <a class="dropdown-item" href="./admin_officer_view.py">View</a>
                        <a class="dropdown-item" href="./admin_officer_accepted.py">Accept</a>
                        <a class="dropdown-item" href="./admin_officer_blocked.py">Cancel</a>
                    </div>
                </li>
                <li class="nav-item dropdown">
                    <a class="nav-link text-white dropdown-toggle" href="#" id="users" data-toggle="dropdown" aria-haspopup="true" aria-expanded="false">Users</a>
                    <div class="dropdown-menu" aria-labelledby="users">
                        <a class="dropdown-item" href="./admin_userview.py">View</a>
                    </div>
                </li>

                <li class="nav-item ">
                      <a class="nav-link text-white" href="./admin_petition_view.py">Petition's</a>
                </li>
            </ul>
        </div>

            """)
print("""
        <div class="content">
 """)

print("""
            </tbody>
        </table>

        <h2>All Officer</h2>
<div class="table-responsive">
    <table class="table table-bordered">
        <thead>
            <tr>
                <th>S.No</th>
                <th>Officer id </th>
                <th>Full Name</th>            
                <th>Email</th>
                <th>Aadhar Number</th>
                <th>password</th>
                <th>Status</th>
                <th>View More</th>
            </tr>
        </thead>
        <tbody>

""")

h = 0
for sk in accepted_officer:
    h = h + 1
    print(f"""
                 <tr>
                <td data-label="ID">{h}</td>
                <td data-label="order ID">{sk[0]}</td>

                <td data-label="full name">{sk[1]}</td>

                <td data-label="Email">{sk[7]}</td>

                <td data-label="Aadhar Number">{sk[9]}</td>


                      <td data-label="password"><input type="password" value="{sk[11]}" style="border:none;" readonly></td>
                <td data-label="Status"><span class="badge badge-success">{sk[10]}</span></td>
                <td > <button class="btn btn-success" data-toggle="modal" data-target="#viewMoreModal{sk[0]}">
                        View More
                    </button></td>
            </tr>
             <div class="modal fade" id="viewMoreModal{sk[0]}" tabindex="-1" role="dialog" 
                aria-labelledby="viewMoreModalLabel{sk[0]}" aria-hidden="true">
                <div class="modal-dialog" role="document">
                    <div class="modal-content">
                        <div class="modal-header">
                            <h5 class="modal-title" id="viewMoreModalLabel{sk[0]}">Officer Details</h5>
                            <button type="button" class="close" data-dismiss="modal" aria-label="Close">
                                <span aria-hidden="true">&times;</span>
                            </button>
                        </div>
                        <div class="modal-body">
                            <p><strong>ID:</strong> {sk[0]}</p>
                            <p><strong>Username:</strong> {sk[1]}</p>
                            <p><strong>profile:</strong><img src="./profile/{sk[12]}" height="50px"></p>
                            <p><strong>Email:</strong> {sk[3]}</p>
                            <p><strong>Shop Name:</strong> {sk[9]}</p>
                            <p><strong>Status:</strong> <span class="badge badge-success">{sk[9]}</span></p>
                            <p><strong>Contact:</strong> {sk[4]}</p>
                            <p><strong>Address:</strong> {sk[5]}</p>
                            <p><strong>DOB :</strong> yy</p>
                        </div>
                        <div class="modal-footer">
                            <button type="button" class="btn btn-secondary" data-dismiss="modal">Close</button>
                        </div>
                    </div>
                </div>
            </div>
    """)

print("""
</table>
        </div>
    </div>
</body>
</html>
""")

con.close()
