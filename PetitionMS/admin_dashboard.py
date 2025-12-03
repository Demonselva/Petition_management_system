#!C:/Users/selva/AppData/Local/Programs/Python/Python311/python.exe

print("Content-type:text/html\r\n\r\n")

import pymysql
import cgi
import cgitb

cgitb.enable()

# Database connection
con = pymysql.connect(host="localhost", user="root", password="", database="petitionms")
cur = con.cursor()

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
            height: 100vh;
            overflow: hidden;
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
            <h2>Welcome to Admin Dashboard</h2>
        </div>
    </div>
</body>
</html>
""")

con.close()
