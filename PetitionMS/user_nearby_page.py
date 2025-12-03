#!C:/Users/selva/AppData/Local/Programs/Python/Python311/python.exe
import re

print("content-type:text/html \r\n\r\n")

import cgi, cgitb, pymysql

# Enable debugging
cgitb.enable()

# Database connection
con = pymysql.connect(host="localhost", user="root", password="", database="petitionms")
cur = con.cursor()

form = cgi.FieldStorage()
user_id = form.getvalue("id")

p = """select * from users where id=%s""" % (user_id)
cur.execute(p)
user = cur.fetchone()

p = """select * from petitions where user_id=%s""" % (user_id)
cur.execute(p)
petitions = cur.fetchall()

print("""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>CivicAI | Home Page</title>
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
        body {
            font-family: Arial, sans-serif;
        }
        .trackmypetition {
            width: 80%;
            margin: 50px auto;
            text-align: center;
        }
        .progress-container {
            display: flex;
            justify-content: space-between;
            position: relative;
            width: 100%;
            max-width: 700px;
            margin: 30px auto;
        }
        .progress-container::before {
            content: "";
            position: absolute;
            top: 50%;
            left: 0;
            width: 100%;
            height: 5px;
            background: lightgray;
            transform: translateY(-50%);
            z-index: -1;
        }
        .progress-step {
            width: 50px;
            height: 50px;
            background: lightgray;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-size: 20px;
            position: relative;
            z-index: 1;
        }
        .progress-step.active {
            background: green;
            animation: bounceIn 0.8s;
        }
        .progress-text {
            margin-top: 10px;
            font-size: 14px;
            font-weight: bold;
            color: #333;
        }
        .progress-container .progress-bar {
            position: absolute;
            top: 50%;
            left: 0;
            width: 0%;
            height: 5px;
            background: green;
            transform: translateY(-50%);
            z-index: -1;
            transition: width 0.5s ease-in-out;
        }
        .table-container { margin:auto}
        .table th { background-color: #007bff; color: white; text-align: center; }
        .table tbody tr:nth-child(even) { background-color: #f2f2f2; }
        .btn-track { background-color: #28a745; color: white; }
        .btn-view { background-color: #17a2b8; color: white; }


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
        /* Container for the Safety Rules */
/* Container for the Safety Rules */
.safety-rules-container {
    background-color: #f8d7da; /* Light red background */
    border-left: 5px solid #dc3545; /* Red border to indicate urgency */
    padding: 20px;
    border-radius: 8px;
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1); /* Subtle shadow for depth */
    max-width: 650px; /* Limit max width for readability */
    margin: 0 auto; /* Center the container */
}

/* Header Styling */
.safety-rules-container h4 {
    font-size: 1.5rem; 
    font-weight: bold;
    color: #dc3545; /* Red color for the title */
    margin-bottom: 15px;
}

/* List Styling */
.safety-rules-container .list-group-item {
    font-size: 1rem;
    font-weight: 500;
    color: #721c24; /* Dark red text color */
    background-color: #f8d7da; /* Ensure the background stays red */
    border: none; /* Remove default borders from list items */
    padding: 12px;
    margin-bottom: 10px;
    border-radius: 5px; /* Rounded corners for each list item */
}

.safety-rules-container .list-group-item:hover {
    background-color: #f5c6cb; /* Slightly darker red on hover */
}

/* Add Font Awesome Warning Icon before each list item */
.safety-rules-container .list-group-item::before {
    content: "\f071"; /* Font Awesome Exclamation Triangle icon */
    font-family: "Font Awesome 5 Free"; /* Specify Font Awesome font */
    font-weight: 900; /* Ensure icon is bold */
    margin-right: 8px;
    color: #dc3545; /* Red icon */
}


    </style>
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
print("""



    <header class="hero animate__animated animate__fadeIn">
        <div>
            <h1 class="display-4 animate__animated animate__zoomIn">Welcome to Our Platform</h1>
            <p class="lead animate__animated animate__fadeInUp animate__delay-1s">Coimbatore thadagam Police station</p>
            <a href="#about" class="btn btn-custom animate__animated animate__fadeInUp animate__delay-2s">Learn More</a>
        </div>
    </header>
    """)
print(f"""
    <div class="container mt-4">
        <div class="row">
            <div class="col-md-4">
                <div class="card text-center" >
                    <div class="card-body">
                        <i class="fas fa-file-alt icon"></i>
                        <h5 ><a href="./user_petition_form.py?id={user_id}" class="card-title text-white">Submit Petition</a></h5>
                        <p class="card-text">File a new petition online.</p>
                    </div>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card text-center" >
                    <div class="card-body">
                        <i class="fas fa-search icon"></i>
                          <h5 ><a href="./user_Track_page.py?id={user_id}" class="card-title text-white">Track My Petition</a></h5>
                        <p class="card-text">Check the status of your petition.</p>
                    </div>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card text-center" >
                    <div class="card-body">
                        <i class="fas fa-map-marker-alt icon"></i>
                      <h5><a href="./user_nearby_page.py?id={user_id}" class="card-title text-white">Nearby Police Station & Court</a></h5>
                        <p class="card-text">Find legal help near you.</p>
                    </div>
                </div>
            </div>
        </div>
    </div>
""")
q = """SELECT * FROM users WHERE id=%s""" % (user_id)
cur.execute(q)
s = cur.fetchone()
# Map district officials
district_officials = {
    "ariyalur": {
        "Commissioner": "Ravi Kumar",
        "Superintendent": "Suresh Babu",
        "Contact": "ariyalur-police@tn.gov.in"
    },
    "chengalpattu": {
        "Commissioner": "Anand Raj",
        "Superintendent": "Meera Joseph",
        "Contact": "chengalpattu-police@tn.gov.in"
    },
    "chennai": {
        "Commissioner": "A. K. Viswanathan",
        "Superintendent": "Shankar Jiwal",
        "Contact": "chennai-police@tn.gov.in"
    },
    "coimbatore": {
        "Commissioner": "Deepak M. Damor",
        "Superintendent": "Balakrishnan",
        "Contact": "coimbatore-police@tn.gov.in"
    },
    "cuddalore": {
        "Commissioner": "Vikram Raj",
        "Superintendent": "Santhosh Kumar",
        "Contact": "cuddalore-police@tn.gov.in"
    },
    "dharmapuri": {
        "Commissioner": "Hari Prasad",
        "Superintendent": "Manoj Varma",
        "Contact": "dharmapuri-police@tn.gov.in"
    },
    "dindigul": {
        "Commissioner": "Lakshmi Narayan",
        "Superintendent": "Arun Kumar",
        "Contact": "dindigul-police@tn.gov.in"
    },
    "erode": {
      "Commissioner": "Vasanth Kumar",
        "Superintendent": "Sridhar Reddy",
        "Contact": "erode-police@tn.gov.in"
    },
    "kallakurichi": {
        "Commissioner": "Rajendran Iyer",
        "Superintendent": "Madhan Raj",
        "Contact": "kallakurichi-police@tn.gov.in"
    },
    "kancheepuram": {
        "Commissioner": "Karthikeyan P",
        "Superintendent": "Gopi N",
        "Contact": "kancheepuram-police@tn.gov.in"
    },
    "kanyakumari": {
        "Commissioner": "Mr. NISHANT KRISHNA, I.A.S",
        "Superintendent": "Vijay Anand",
        "Contact": "commr.nagarcoil@tn.gov.in"
    },
    "karur": {
        "Commissioner": "Venkatesh Reddy",
        "Superintendent": "Rajesh Kumar",
        "Contact": "karur-police@tn.gov.in"
    },
    "krishnagiri": {
        "Commissioner": "Hari Mohan",
        "Superintendent": "Ashok Kumar",
        "Contact": "krishnagiri-police@tn.gov.in"
    },
    "madurai": {
        "Commissioner": "David Asirvatham",
        "Superintendent": "S. Davidson Devasirvatham",
        "Contact": "madurai-police@tn.gov.in"
    },
    "nagapattinam": {
        "Commissioner": "Shivakumar R",
        "Superintendent": "Balaji Krishnan",
        "Contact": "nagapattinam-police@tn.gov.in"
    },
    "namakkal": {
        "Commissioner": "Sudhakar N",
        "Superintendent": "Vignesh R",
        "Contact": "namakkal-police@tn.gov.in"
    },
    "perambalur": {
        "Commissioner": "Vivek Ranjan",
        "Superintendent": "Ashwin Kumar",
        "Contact": "perambalur-police@tn.gov.in"
    },
    "pudukkottai": {
        "Commissioner": "Mahesh Iyer",
        "Superintendent": "Varun R",
        "Contact": "pudukkottai-police@tn.gov.in"
    },
    "ramanathapuram": {
        "Commissioner": "Narayanasamy",
        "Superintendent": "Hari Sankar",
        "Contact": "ramanathapuram-police@tn.gov.in"
    },
    "salem": {
        "Commissioner": "Rajeshwari Devi",
        "Superintendent": "Baskar P",
        "Contact": "salem-police@tn.gov.in"
    },
    "sivaganga": {
        "Commissioner": "Vikram K",
        "Superintendent": "Sakthi Vel",
        "Contact": "sivaganga-police@tn.gov.in"
    },
    "thanjavur": {
        "Commissioner": "Murugan R",
        "Superintendent": "Ganesh Kumar",
        "Contact": "thanjavur-police@tn.gov.in"
    },
    "theni": {
        "Commissioner": "Saravanan P",
        "Superintendent": "Suresh V",
        "Contact": "theni-police@tn.gov.in"
    },
    "thoothukudi": {
        "Commissioner": "Ravi Kumar",
        "Superintendent": "Prakash P",
        "Contact": "thoothukudi-police@tn.gov.in"
    },
    "tiruchirappalli": {
        "Commissioner": "Kamalnathan R",
        "Superintendent": "Dinesh R",
        "Contact": "tiruchirappalli-police@tn.gov.in"
    },
    "tirunelveli": {
        "Commissioner": "Arun Prasad",
        "Superintendent": "Siva Kumar",
        "Contact": "tirunelveli-police@tn.gov.in"
    },
    "tirupattur": {
        "Commissioner": "Yogesh Kumar",
        "Superintendent": "Anand R",
        "Contact": "tirupattur-police@tn.gov.in"
    },
    "tiruvannamalai": {
        "Commissioner": "Madhan Mohan",
        "Superintendent": "Vignesh Kumar",
        "Contact": "tiruvannamalai-police@tn.gov.in"
    },
    "vellore": {
        "Commissioner": "Gopal Krishna",
        "Superintendent": "Ravi R",
        "Contact": "vellore-police@tn.gov.in"
    },
    "viluppuram": {
        "Commissioner": "Srinivasan R",
        "Superintendent": "Vinoth Kumar",
        "Contact": "viluppuram-police@tn.gov.in"
    },
    "virudhunagar": {
        "Commissioner": "Manikandan S",
        "Superintendent": "Sridhar Kumar",
        "Contact": "virudhunagar-police@tn.gov.in"
    }
}

city = s[10]  # Assuming city is at index 10
official = district_officials.get(city, None)  # Assuming city is stored at index 10

if official:
    print(f"""
    <!-- Map Section -->
    <div class="text-center my-4">
     <h4 class="highlight-title">Nearby Police Stations & Courts in {city}</h4>

        <iframe id="mapFrame" src="https://www.google.com/maps?q=police+station+and+court+in+{city}&output=embed" width="100%" height="400" style="border:0;" allowfullscreen></iframe>
    </div>

      <!-- Higher Official Profile Section -->
            <div id="officialProfile" class="text-center my-4">
                <h4>District Higher Officials of <b>{city}</b></h4>
          
                <p><strong>Commissioner:</strong> {official['Commissioner']}</p>
                <p><strong>Superintendent:</strong> {official['Superintendent']}</p>
                <p><strong>Contact:</strong> <a href="mailto:{official['Contact']}">{official['Contact']}</a></p>
             
            </div>

            <!-- Basic Citizen Rules Section -->
         <!-- Basic Citizen Rules Section -->
<!-- Basic Citizen Rules Section -->
<div class="safety-rules-container text-center my-4">
    <h4>Basic Online Safety Rules</h4>
    <ul class="list-group mx-auto">
        <li class="list-group-item">Use strong and unique passwords.</li>
        <li class="list-group-item">Be cautious of phishing scams and suspicious emails.</li>
        <li class="list-group-item">Enable two-factor authentication (2FA) where possible.</li>
        <li class="list-group-item">Do not share personal information publicly.</li>
        <li class="list-group-item">Report cyber crimes to local authorities.</li>
    </ul>
</div>


""")
else:
    print("""<p>No officials available for this district.</p>""")


print("""

    <section id="about" class="section bg-light">
        <div class="container">
            <h2 class="text-center">About Us</h2>
            <p class="text-center">CivicAI is a technology-driven platform dedicated to revolutionizing public service management. Our mission is to enhance 
                 governance efficiency through AI-driven automation, ensuring transparency, accountability, and seamless citizen engagement.</p>
        </div>
    </section>

   <section id="judges" class="section judges">
    <div class="container">
        <h2 class="text-center">Top Judges in Tamil Nadu</h2>
        <div class="row">
            <div class="col-md-4">
                <div class="card p-4 shadow-lg">
                    <img src="./homepage/S-Manikumar-janmabhumi.in_.webp" alt="Justice S. Manikumar">
                    <h4 class="highlight-title" >Justice S. Manikumar</h4>
                    <p>Email: <a href="mailto:manikumar@tn.gov.in">manikumar@tn.gov.in</a></p>
                    <p>Case Study: High-profile cases related to constitutional law and civil rights in Tamil Nadu.</p>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card p-4 shadow-lg">
                    <img src="./homepage/Traja.avif" alt="Justice T. Raja">
                    <h4 class="highlight-title" >Justice T. Raja</h4>
                    <p>Email: <a href="mailto:raja@tn.gov.in">raja@tn.gov.in</a></p>
                    <p>Case Study: Cases involving criminal law and public safety in the region.</p>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card p-4 shadow-lg">
                    <img src="./homepage/kirupakaran.jpg" alt="Justice N. Kirubakaran" height="180px">
                    <h4 class="highlight-title">Justice N. Kirubakaran</h4>
                    <p>Email: <a href="mailto:kirubakaran@tn.gov.in">kirubakaran@tn.gov.in</a></p>
                    <p>Case Study: Landmark decisions related to human rights and environmental law.</p>
                </div>
            </div>
        </div>
    </div>
</section>


    <section id="features" class="section bg-light">
        <div class="container">
            <h2 class="text-center">Our Key Features</h2>
            <p class="text-center">Explore the innovative features that make CivicAI a powerful solution.</p>

            <div class="row">
                <div class="col-md-4">
                    <div class="feature-card">
                        <img src="./homepage/pic3.jpg" alt="AI-Powered Petition Analysis">
                        <h4>AI-Powered Petition Analysis</h4>
                        <p>Automatically classify and prioritize petitions using AI-driven insights.</p>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="feature-card">
                        <img src="./homepage/pic4.jpg" alt="Real-Time Status Updates">
                        <h4>Real-Time Status Updates</h4>
                        <p>Track petitions in real-time and receive automated notifications.</p>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="feature-card">
                        <img src="./homepage/pic5.webp" alt="Data-Driven Insights">
                        <h4>Data-Driven Insights</h4>
                        <p>Visualize petition trends, issue patterns, and department performance.</p>
                    </div>
                </div>
            </div>

            <div class="row mt-4">
                <div class="col-md-4">
                    <div class="feature-card">
                        <img src="./homepage/pic6.jpg" alt="Automated Grievance Tracking">
                        <h4>Automated Grievance Tracking</h4>
                        <p>Ensure seamless tracking, follow-ups, and resolution of grievances.</p>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="feature-card">
                        <img src="./homepage/pic7.webp" alt="Multilingual Support">
                        <h4>Multilingual Support</h4>
                        <p>Users can submit petitions and receive responses in multiple languages.</p>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="feature-card">
                        <img src="./homepage/pic8.jpg" alt="Secure Document Management">
                        <h4>Secure Document Management</h4>
                        <p>Upload, verify, and manage important petition-related documents securely.</p>
                    </div>
                </div>
            </div>
        </div>
    </section>





    <footer class="bg-dark text-white text-center py-5 animate__animated animate__fadeInUp">
        <div>
            <h3 class="animate__animated animate__zoomIn">Stay Connected</h3>
            <p class="lead animate__animated animate__fadeInUp animate__delay-1s">Follow us on social media for the latest updates.</p>
            <a href="#" class="btn btn-custom animate__animated animate__fadeInUp animate__delay-2s">Contact Us</a>
        </div>
        <p class="mt-4">&copy; 2025 BrandName. All Rights Reserved.</p>
    </footer>
    """)

print("""
</body>
</html>

""")