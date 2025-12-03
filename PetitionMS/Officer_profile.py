#!C:/Users/selva/AppData/Local/Programs/Python/Python311/python.exe
import datetime
import re

import cgi, cgitb, pymysql

# Enable debugging
cgitb.enable()

print("Content-type:text/html\r\n\r\n")

# Database connection
con = pymysql.connect(host="localhost", user="root", password="", database="petitionms")
cur = con.cursor()

form = cgi.FieldStorage()
officer_id = form.getvalue("id")

p = """select * from officials where officer_id=%s""" % (officer_id)
cur.execute(p)
officer = cur.fetchone()

email = officer[7]

q = """SELECT * FROM petitions WHERE authority_email = %s and status="Action_taken";"""
cur.execute(q, (email,))
petitions = cur.fetchall()

print("""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>CivicAI | Officer</title>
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
/* Services Section Styling */
.section.services {
    padding: 60px 0;
    background-color: #f8f9fa;
}

/* Container Styling */
.container {
    max-width: 1200px;
    margin: auto;
}

/* Section Title */
.section.services h2 {
    font-size: 2.5rem;
    font-weight: bold;
    color: #333;
    margin-bottom: 40px;
}

/* Service Card */
.services .card {
    border: none;
    border-radius: 12px;
    transition: transform 0.3s ease-in-out, box-shadow 0.3s ease-in-out;
    background: white;
    text-align: center;
    padding: 30px;
    min-height: 380px; /* Increased height for balance */
}

/* Service Card Hover Effect */
.services .card:hover {
    transform: translateY(-8px);
    box-shadow: 0px 12px 25px rgba(0, 0, 0, 0.2);
}

/* Service Card Image */
.services .card img {

    width: 320px; /* Increased size */
    height: 190px; /* Consistent shape */

    margin-bottom: 20px;
    object-fit: contain;
    transition: transform 0.3s ease-in-out;
}

/* Service Card Title */
.services .card h4 {
    font-size: 1.8rem;
    font-weight: 600;
    color: #007bff;
    margin-bottom: 15px;
}

/* Service Card Description */
.services .card p {
    font-size: 1.2rem;
    color: #555;
    line-height: 1.8;
}

/* Responsive Design */
@media (max-width: 992px) {
    .services .card {
        min-height: auto;
        margin-bottom: 20px;
    }
}

@media (max-width: 768px) {
    .section.services h2 {
        font-size: 2rem;
    }

    .services .card h4 {
        font-size: 1.5rem;
    }

    .services .card p {
        font-size: 1.1rem;
    }

    .services .card img {
        width: 320px; /* Increased size */
    height: 190px; /* Consistent shape */
    }
}
/* Features Section */
#features {
    padding: 60px 0;
    text-align: center;
}

.feature-card {
    background: #fff;
    border-radius: 12px;
    padding: 30px;
    text-align: center;
    transition: all 0.3s ease-in-out;
    box-shadow: 0px 8px 20px rgba(0, 0, 0, 0.1);
}

.feature-card:hover {
    transform: translateY(-8px);
    box-shadow: 0px 12px 25px rgba(0, 0, 0, 0.2);
}

.feature-card img {
    width: 120px;
    height: 120px;
    object-fit: contain;
    margin-bottom: 15px;
}

.feature-card h4 {
    font-size: 1.5rem;
    font-weight: 600;
    color: #007bff;
}

.feature-card p {
    font-size: 1.1rem;
    color: #555;
    line-height: 1.8;
}
.feature-card img{
    width: 320px; /* Increased size */
    height: 190px; /* Consistent shape */
}

/* Team Section */
#team {
    padding: 60px 0;
    text-align: center;
}

.team-card {
    background: #f8f9fa;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    box-shadow: 0px 8px 15px rgba(0, 0, 0, 0.1);
    transition: transform 0.3s ease-in-out;
}

.team-card:hover {
    transform: scale(1.05);
    box-shadow: 0px 10px 20px rgba(0, 0, 0, 0.15);
}

.team-card img {
    width: 120px;
    height: 120px;
    object-fit: cover;
    border-radius: 50%;
    margin-bottom: 15px;
}

.team-card h5 {
    font-size: 1.4rem;
    font-weight: 600;
    color: #333;
}

.team-card p {
    font-size: 1.1rem;
    color: #555;
}

.guide {
    background: #007bff;
    color: white;
    padding: 25px;
}

.guide h5 {
    color: white;
}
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
           .highlight-title {
    font-size: 1.5rem;            /* Size of the text */
    font-weight: bold;            /* Make the text bold */
    color: #004085;               /* Dark blue color */
    background-color: #cce5ff;    /* Light blue background */
    padding: 10px;                /* Add some padding around the text */
    border-radius: 5px;           /* Rounded corners */
    text-align: center;           /* Center the text */
    margin-bottom: 20px;          /* Space below the title */
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);  /* Add a subtle shadow */
}    
h2 {
    font-size: 28px;
    font-weight: bold;
    color: #2c3e50; /* Dark blue-gray */
    text-align: center;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 15px;
    padding: 10px;
    border-bottom: 3px solid #3498db; /* Blue underline */
    display: inline-block;
}
body {
      background: #f0f2f5;
      font-family: 'Inter', sans-serif;
      margin: 0;
      padding: 20px;
    }

    .officer-card {
      max-width: 800px;
      margin: auto;
      background: #ffffff;
      padding: 30px;
      border-radius: 16px;
      box-shadow: 0 10px 25px rgba(0, 0, 0, 0.08);
      position: relative;
    }

    .profile-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 25px;
    }

    .profile-info {
      display: flex;
      align-items: center;
    }

    .profile-pic {
      width: 100px;
      height: 100px;
      object-fit: cover;
      border-radius: 50%;
      border: 4px solid #007bff;
      margin-right: 20px;
    }

    .profile-name {
      font-size: 22px;
      font-weight: 600;
      color: #333;
    }

    .badge-number {
      font-size: 14px;
      color: #777;
    }

    .edit-btn {
      background: #e7f1ff;
      color: #007bff;
      border: none;
      padding: 8px 16px;
      border-radius: 6px;
      font-weight: 500;
      cursor: pointer;
      transition: 0.3s ease;
    }

    .edit-btn:hover {
      background: #d0e5ff;
    }

    .details-table {
      width: 100%;
      margin-top: 20px;
      border-collapse: collapse;
    }

    .details-table td {
      padding: 10px 8px;
      vertical-align: top;
      font-size: 15px;
    }

    .details-table td.label {
      font-weight: 600;
      color: #555;
      width: 30%;
    }

    .details-table td.value {
      color: #333;
    }

    .action-buttons {
      margin-top: 30px;
      text-align: center;
    }

    .action-buttons button {
      background: #007bff;
      color: #fff;
      border: none;
      padding: 10px 20px;
      margin: 0 10px;
      font-size: 14px;
      border-radius: 6px;
      cursor: pointer;
      transition: 0.3s ease;
    }

    .action-buttons button:hover {
      background: #0056b3;
    }



    </style>
    """)
print(f"""
    <scritp>
     let userId ={officer_id};
    </script>
""")
print(f"""
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark fixed-top">
        <a class="navbar-brand" href="./officer_home_page.py?id={officer_id}">CivicAI</a>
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
                    <img src="./officialprofile/{officer[12]}" alt="Profile" class="rounded-circle" width="35" height="35" style="border: 2px solid #ddd; transition: transform 0.2s;" onmouseover="this.style.transform='scale(1.1)'" onmouseout="this.style.transform='scale(1)'">
                    <span class="ml-2">{officer[1]}</span>
                </a>
                <div class="dropdown-menu dropdown-menu-right" aria-labelledby="userDropdown">
                <a class="dropdown-item" href="./Officer_profile.py?id={officer_id}">Profile</a>

                <a class="dropdown-item" href="./officer_home_page.py?id={officer_id}">Home</a>
                <a class="dropdown-item" href="./officer_monitor_petition.py?id={officer_id}">Monitor Petition</a>
                  <a class="dropdown-item" href="./officer_address_petition.py?id={officer_id}">Address Petitions</a>
                <a class="dropdown-item" href="./officer_petition_solved.py?id={officer_id}">Resolve Petitions</a>
                <a class="dropdown-item" href="./officer_petition_history.py?id={officer_id}">Petitions History</a>

                    <div class="dropdown-divider"></div>
                    <a class="dropdown-item text-danger" href="./homepage.py">Logout</a>
                </div>
            </li>

            </ul>
        </div>
    </nav>
    """)

print(f"""
<div class="officer-card">
  <div class="profile-header">
    <div class="profile-info">
      <img src="./officialprofile/{officer[12]}" class="profile-pic" alt="Profile Picture">
      <div>
        <div class="profile-name">{officer[1]}</div>
        <div class="badge-number">Badge No: {officer[8]}</div>
      </div>
    </div>
    <button class="edit-btn">Edit</button>
  </div>

  <table class="details-table">
    <tr><td class="label">Officer ID:</td><td class="value">{officer_id}</td></tr>
    <tr><td class="label">Full Name:</td><td class="value">{officer[1]}</td></tr>
    <tr><td class="label">Rank:</td><td class="value">{officer[2]}</td></tr>
    <tr><td class="label">Department:</td><td class="value">{officer[3]}</td></tr>
    <tr><td class="label">Station:</td><td class="value">{officer[4]}</td></tr>
    <tr><td class="label">City:</td><td class="value">{officer[5]}</td></tr>
    <tr><td class="label">Contact:</td><td class="value">+91 {officer[6]}</td></tr>
    <tr><td class="label">Email:</td><td class="value">{officer[7]}</td></tr>
    <tr><td class="label">Aadhar Number:</td><td class="value">{officer[9]}</td></tr>
    <tr><td class="label">Verification Status:</td><td class="value">{officer[10]}</td></tr>
    <tr><td class="label">Officer ID Card:</td><td class="value"><a href="./officerid/{officer[13]}" target="_blank">VIEW</a></td></tr>
    <tr><td class="label">Added On:</td><td class="value">{officer[14]}</td></tr>
  </table>

  <div class="action-buttons">
    <button onclick="alert('Update Profile Clicked')">Update Profile</button>
    <button onclick="alert('Change Password Clicked')">Change Password</button>
  </div>
</div>
""")
print("""
</body>
</html>

""")