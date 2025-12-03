#!C:/Users/selva/AppData/Local/Programs/Python/Python311/python.exe
import datetime

print("Content-type:text/html\r\n\r\n")

import pymysql
import cgi
import cgitb

cgitb.enable()

# Database connection
con = pymysql.connect(host="localhost", user="root", password="", database="petitionms")
cur = con.cursor()


querry="""select * from users"""
cur.execute(querry)
result=cur.fetchall()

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
        

        <div class="content">
            <h2>user's</h2>
            <div class="table-responsive">
    <table class="table table-bordered">
        <thead>
            <tr>
                <th>S.No</th>
                <th>added on</th>
                <th>profile Picture</th>
                <th>Full Name</th>            
                <th>Email</th>
                <th>Aadhar Number</th>
                <th>password</th>
              
                <th>View More</th>
            </tr>
        </thead>
        <tbody>
""")

def format_datetime(value):
    """Convert string to datetime object and format it as dd/mm/yyyy hh:mm AM/PM."""
    if isinstance(value, str):
        sk_datetime = datetime.strptime(value, "%Y-%m-%d %H:%M:%S")  # Adjust format if necessary
    else:
        sk_datetime = value  # If already a datetime object

    return sk_datetime.strftime("%d/%m/%Y")


h=0
for sk in result:
    if isinstance(sk[12], str):
        sk_datetime = datetime.strptime(sk[12], "%Y-%m-%d %H:%M:%S")  # Adjust format if necessary
    else:
        sk_datetime = sk[12]  # If already a datetime object

    formatted_datetime = sk_datetime.strftime("%d/%m/%Y")

    h+=1
    print(f"""
 <tr>
                <td data-label="ID">{h}</td>
                <td data-label="Added on">{formatted_datetime}</td>
                <td data-label="Profile picture"><img src="./userprofile/{sk[1]}" height="100px"></td>
                
                <td data-label="full name">{sk[2]}</td>

                <td data-label="Email">{sk[4]}</td>
               
                <td data-label="Aadhar Number">{sk[6]}</td>
               

                      <td data-label="password"><input type="password" value="{sk[5]}" style="border:none;" readonly></td>
               
                <td > <button class="btn btn-success" data-toggle="modal" data-target="#viewMoreModal{sk[0]}">
                        View More
                    </button></td>
            </tr>
             <div class="modal fade" id="viewMoreModal{sk[0]}" tabindex="-1" role="dialog" 
                aria-labelledby="viewMoreModalLabel{sk[0]}" aria-hidden="true">
                <div class="modal-dialog" role="document">
                    <div class="modal-content">
                        <div class="modal-header">
                            <h5 class="modal-title" id="viewMoreModalLabel{sk[0]}">User Details</h5>
                            <button type="button" class="close" data-dismiss="modal" aria-label="Close">
                                <span aria-hidden="true">&times;</span>
                            </button>
                        </div>
                        <div class="modal-body">
                            <p><strong>ID:</strong> {sk[0]}</p>
                            <p><strong>Username:</strong> {sk[3]}</p>
                            <p><strong>profile:</strong><img src="./userprofile/{sk[1]}" height="50px"></p>
                            <p><strong>Email:</strong> {sk[4]}</p>
                            <p><strong>aadhar number:</strong> {sk[6]}</p>
        
                            <p><strong>Contact:</strong> {sk[7]}</p>
                            <p><strong>Address:</strong> {sk[8]}</p>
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
