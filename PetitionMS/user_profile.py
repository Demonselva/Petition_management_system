#!C:/Users/selva/AppData/Local/Programs/Python/Python311/python.exe
import re


import cgi, cgitb, pymysql

# Enable debugging
cgitb.enable()

print("Content-type:text/html\r\n\r\n")

# Database connection
con = pymysql.connect(host="localhost", user="root", password="", database="petitionms")
cur = con.cursor()

form = cgi.FieldStorage()
user_id = form.getvalue("id")

p = """select * from users where id=%s""" % (user_id)
cur.execute(p)
user = cur.fetchone()

print("""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>CivicAI | User Profile</title>
    <link rel="stylesheet" href="https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/css/bootstrap.min.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.1.1/animate.min.css">
    <script src="https://code.jquery.com/jquery-3.3.1.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/popper.js/1.14.7/umd/popper.min.js"></script>
    <script src="https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/js/bootstrap.min.js"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">
    <style>

        body {
            font-family: 'Arial', sans-serif;
        }
        /* Navbar Styling */
.navbar {
    background: linear-gradient(to right, #2C3E50, #4CA1AF); /* Dark to Light Blue Gradient */
    padding: 12px 20px;
    box-shadow: 0px 3px 8px rgba(0, 0, 0, 0.2);
}

/* Brand Logo */
.navbar-brand {
    font-size: 1.7rem;
    font-weight: bold;
    color: white !important;
    letter-spacing: 1px;
}

/* Navbar Links */
.navbar-nav .nav-item .nav-link {
    color: white !important;
    font-size: 1rem;
    font-weight: 600;
    padding: 10px 15px;
}

/* Navbar Links Hover Effect */
.navbar-nav .nav-item .nav-link:hover {
    background: rgba(255, 255, 255, 0.2);
    border-radius: 5px;
}

/* Navbar Toggler */
.navbar-toggler {
    border: none;
    background-color: rgba(255, 255, 255, 0.2);
    padding: 8px 10px;
    border-radius: 5px;
}

/* Toggler Icon */
.navbar-toggler-icon {
    filter: invert(1); /* Makes it white */
}

/* Buttons in Navbar */
.btn-primary, .btn-success {
    border-radius: 5px;
    font-weight: bold;
    padding: 8px 15px;
    font-size: 1rem;
    border: none;
}

/* Primary Button */
.btn-primary {
    background: #007bff;
    color: white;
}

/* Success Button */
.btn-success {
    background: #28a745;
    color: white;
}

/* Button Hover Effects */
.btn-primary:hover {
    background: #0056b3;
}

.btn-success:hover {
    background: #218838;
}

/* Responsive Design */
@media (max-width: 991px) {
    .navbar-nav {
        text-align: center;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 5px;
        padding: 10px;
    }
    .navbar-nav .nav-item {
        margin-bottom: 5px;
    }
}

        .hero {
            background: url('./homepage/CB03_Police_station.jpg') no-repeat center;
            background-size: cover;
            height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            text-align: center;
            position: relative;
            overflow: hidden;
        }
        .hero::after {
            content: "";
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.5);
        }
        .hero div {
            position: relative;
            z-index: 2;
        }
        .btn-custom {
            background-color: #ff5733;
            color: white;
            padding: 12px 25px;
            border-radius: 8px;
            transition: all 0.3s ease;
        }
        .btn-custom:hover {
            background-color: #c70039;
        }
        .section {
            padding: 80px 20px;
            text-align: center;
        }
        .services .card {
            transition: transform 0.3s ease-in-out;
        }
        .services .card:hover {
            transform: translateY(-10px);
        }
        /* Services Section Styling */

.navbar {
            background: linear-gradient(45deg, #2c3e50, #4ca1af);
            padding: 15px;
        }

        .navbar-nav .nav-item {
            margin-left: 15px;  /* Add spacing between buttons */
        }

        /* Dropdown Styling */
        .dropdown-menu {
            background: white;
            border-radius: 10px;
            box-shadow: 0px 4px 8px rgba(0, 0, 0, 0.1);
            min-width: 220px;
            padding: 10px;
        }

        .dropdown-menu .dropdown-item {
            padding: 10px 20px;
            font-size: 16px;
            font-weight: bold;
            color: #2c3e50;
            transition: background 0.3s ease-in-out;
            border-radius: 5px;
        }

        .dropdown-menu .dropdown-item:hover {
            background: #4ca1af;
            color: white;
        }

        /* Button Styling */
        .btn-custom {
            padding: 10px 20px;
            font-size: 16px;
            font-weight: bold;
            border-radius: 25px;
        }

        .btn-success {
            background: #28a745;
            border: none;
        }

        .btn-success:hover {
            background: #218838;
        }

        .btn-primary {
            background: #007bff;
            border: none;
        }

        .btn-primary:hover {
            background: #0056b3;
        }
        .card {
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            cursor: pointer;
            border-radius: 15px;
        }
        .card:hover {
            transform: scale(1.05);
            box-shadow: 0px 4px 20px rgba(0, 0, 0, 0.2);
        }
        .card-body {
            background: linear-gradient(to right, #2C3E50, #4CA1AF);
            color: white;
            border-radius: 15px;
        }
        .icon {
            font-size: 40px;
            margin-bottom: 10px;
        }
          body {
            background-color: #f8f9fa;
        }
        body {
            background: #f4f6f9;
            font-family: 'Poppins', sans-serif;
            margin: 0;
            padding: 0;
        }

        .profile-card {
            max-width: 400px;
            margin: 80px auto;
            background: #ffffff;
            border-radius: 20px;
            box-shadow: 0 15px 25px rgba(0, 0, 0, 0.1);
            padding: 30px;
            text-align: center;
            position: relative;
            transition: all 0.3s ease;
        }

        .edit-btn {
            position: absolute;
            top: 20px;
            right: 20px;
            background: #e7f1ff;
            color: #007bff;
            border: none;
            padding: 6px 12px;
            font-size: 14px;
            border-radius: 6px;
            cursor: pointer;
            transition: background 0.2s ease;
        }

        .edit-btn:hover {
            background: #cfe2ff;
        }

        .profile-pic {
            width: 120px;
            height: 120px;
            border-radius: 50%;
            object-fit: cover;
            border: 4px solid #007bff;
            margin-bottom: 15px;
            transition: transform 0.3s ease;
        }

        .profile-pic:hover {
            transform: scale(1.05);
        }

        .profile-name {
            font-size: 22px;
            font-weight: 600;
            margin: 10px 0 5px;
            color: #333;
        }

        .profile-role {
            font-size: 14px;
            color: #777;
            margin-bottom: 20px;
        }

        .info-list {
            text-align: left;
            margin-top: 20px;
        }

        .info-list p {
            margin: 10px 0;
            font-size: 15px;
            color: #444;
        }

        .info-label {
            font-weight: 500;
            color: #666;
            margin-right: 5px;
        }

        .logout-btn {
            margin-top: 25px;
            background: #dc3545;
            color: white;
            border: none;
            padding: 10px 18px;
            font-size: 14px;
            border-radius: 6px;
            cursor: pointer;
            transition: background 0.3s ease;
        }

        .logout-btn:hover {
            background: #c82333;
        }

        .editable {
            border: 1px solid #ddd;
            padding: 6px 10px;
            border-radius: 6px;
            width: 100%;
            margin-top: 5px;
            font-size: 14px;
        }

    </style>
    """)
print(f"""
    <scritp>
     let userId ={user_id};
    </script>
""")
print(f"""
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark fixed-top">
          <a class="navbar-brand" href="./user_home_page.py?id={user_id}">CivicAI</a>
        <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#navbarNav">
            <span class="navbar-toggler-icon"></span>
        </button>
        <div class="collapse navbar-collapse" id="navbarNav">
            <ul class="navbar-nav ml-auto">
                <li class="nav-item"><a class="nav-link" href="#about">About</a></li>
                <li class="nav-item"><a class="nav-link" href="#services">Services</a></li>
                <li class="nav-item"><a class="nav-link" href="#features">Features</a></li>

                <li class="nav-item dropdown">
                <a class="nav-link dropdown-toggle d-flex align-items-center" href="#" id="userDropdown" role="button" data-toggle="dropdown" aria-haspopup="true" aria-expanded="false">
                    <img src="./userprofile/{user[1]}" alt="Profile" class="rounded-circle" width="35" height="35" style="border: 2px solid #ddd; transition: transform 0.2s;" onmouseover="this.style.transform='scale(1.1)'" onmouseout="this.style.transform='scale(1)'">
                    <span class="ml-2">{user[3]}</span>
                </a>
                <div class="dropdown-menu dropdown-menu-right" aria-labelledby="userDropdown">
                <a class="dropdown-item" href="./user_profile.py?id={user_id}">Profile</a>
                 
                <a class="dropdown-item" href="./user_home_page.py?id={user_id}">Home</a>
                <a class="dropdown-item" href="./user_petition_form.py?id={user_id}">Submit Petition</a>
                  <a class="dropdown-item" href="./user_Track_page.py?id={user_id}">Track My Petition</a>
                <a class="dropdown-item" href="./user_nearby_page.py?id={user_id}">Near By Help</a>
                    
                    <div class="dropdown-divider"></div>
                    <a class="dropdown-item text-danger" href="./homepage.py">Logout</a>
                </div>
            </li>

            </ul>
        </div>
    </nav>
    """)
print(f"""


<div class="container mt-5">
    <div class="profile-card">
      <button class="edit-btn" data-toggle="modal" data-target="#editModal">
    <i class="fas fa-edit"></i>
</button>

<!-- Edit Modal -->
<div class="modal fade" id="editModal" tabindex="-1" role="dialog" aria-labelledby="editModalLabel" aria-hidden="true">
    <div class="modal-dialog" role="document">
        <div class="modal-content">
            <div class="modal-header">
                <h5 class="modal-title" id="editModalLabel">Edit Details</h5>
                <button type="button" class="close" data-dismiss="modal" aria-label="Close">
                    <span aria-hidden="true">&times;</span>
                </button>
            </div>
            <div class="modal-body">
                <form id="editForm" action="update_user.py" method="POST">
                    <div class="container">
        <div class="form-group row">
            <label for="email" class="col-sm-3 col-form-label text-right">Email</label>
            <div class="col-sm-9">
                <input type="text" id="email" name="email" class="form-control" value="{user[4]}">
            </div>
        </div>

        <div class="form-group row">
            <label for="aadhar" class="col-sm-3 col-form-label text-right">Aadhaar</label>
            <div class="col-sm-9">
                <input type="text" id="aadhar" name="aadhar" class="form-control" value="{user[6]}">
            </div>
        </div>

        <div class="form-group row">
            <label for="phone" class="col-sm-3 col-form-label text-right">Phone</label>
            <div class="col-sm-9">
                <input type="text" id="phone" name="phone" class="form-control" value="{user[7]}">
            </div>
        </div>

        <div class="form-group row">
            <label for="address" class="col-sm-3 col-form-label text-right">Address</label>
            <div class="col-sm-9">
                <input type="text" id="address" name="address" class="form-control" value="{user[8]}">
            </div>
        </div>

        <div class="form-group row">
            <label for="state" class="col-sm-3 col-form-label text-right">State</label>
            <div class="col-sm-9">
                <input type="text" id="state" name="state" class="form-control" value="{user[9]}">
            </div>
        </div>

        <div class="form-group row">
            <label for="city" class="col-sm-3 col-form-label text-right">City</label>
            <div class="col-sm-9">
                <input type="text" id="city" name="city" class="form-control" value="{user[10]}">
            </div>
        </div>
    </div>
                </form>
            </div>
            <div class="modal-footer">
                <button type="button" class="btn btn-secondary" data-dismiss="modal">Cancel</button>
                <button type="submit" class="btn btn-primary" form="editForm">Update</button>
            </div>
        </div>
    </div>
</div>


        <img id="profilePic" src="./userprofile/{user[1]}" class="profile-pic" alt="Profile Picture">
        <h3 id="fullName">{user[2]}</h3>
        <p id="username">@{user[3]}</p>
        
        <label for="uploadPic" class="btn btn-primary btn-sm">Upload Picture</label>
        <input type="file" id="uploadPic" class="d-none" accept="image/*">

        <div class="info-list mt-3">
            <p><strong>Email:</strong> <input id="email" class="editable" type="text" value="{user[4]}" disabled></p>
            <p><strong>Aadhaar:</strong> <input id="aadhar" class="editable" type="text" value="{user[6]}" disabled></p>
            <p><strong>Phone:</strong> <input id="phone" class="editable" type="text" value="{user[7]}" disabled></p>
            <p><strong>Address:</strong> <input id="address" class="editable" type="text" value="{user[8]}" disabled></p>
            <p><strong>State:</strong> <input id="state" class="editable" type="text" value="{user[9]}" disabled></p>
            <p><strong>City:</strong> <input id="city" class="editable" type="text" value="{user[10]}" disabled></p>
           
        </div>

        <button class="btn btn-danger logout-btn" onclick">Logout</button>
    </div>
</div>

    """)


print("""
</body>
</html>

""")