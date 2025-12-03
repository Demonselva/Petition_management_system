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

q = """SELECT * FROM petitions WHERE authority_email = %s ;"""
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
        <!-- Monitor Petition -->
        <div class="col-md-3">
            <div class="card text-center">
                <div class="card-body">
                    <i class="fas fa-eye icon"></i>
                    <h5><a href="./officer_monitor_petition.py?id={officer_id}" class="card-title text-white">Monitor Petitions</a></h5>
                    <p class="card-text">Track petitions and monitor their progress.</p>
                </div>
            </div>
        </div>

        <!-- Address Petition -->
        <div class="col-md-3">
            <div class="card text-center">
                <div class="card-body">
                    <i class="fas fa-check-circle icon"></i>
                    <h5><a href="./officer_address_petition.py?id={officer_id}" class="card-title text-white">Address Petition</a></h5>
                    <p class="card-text">Take necessary action on petitions.</p>
                </div>
            </div>
        </div>

        <!-- View Petition History -->
        <div class="col-md-3">
            <div class="card text-center">
                <div class="card-body">
                     <i class="fas fa-handshake icon"></i>
                    <h5><a href="./officer_petition_solved.py?id={officer_id}" class="card-title text-white">Solve Petitions</a></h5>
                    <p class="card-text">Solve the Petitions which are addressed</p>
                </div>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card text-center">
                <div class="card-body">
                    <i class="fas fa-history icon"></i>
                    <h5><a href="./officer_petition_history.py?id={officer_id}" class="card-title text-white">View Petition History</a></h5>
                    <p class="card-text">View the history of all petitions handled by the officer.</p>
                </div>
            </div>
        </div>
    </div>
</div>

""")
print(""" <div class="content container">
            <h2>Petition's</h2>
            <div class="table-responsive">
    <table class="table table-bordered">
        <thead>
            <tr>
                <th>S.No</th>
                <th>added on</th>
                <th>Name</th>
                <th>Email</th>            
                <th>Address</th>
                <th>priority</th>
                <th>Details</th>
                <th>status</th>
                <th>View More</th>
                <th>Delete</th>
            </tr>
        </thead>
        <tbody>
      """)
h = 0

for petition in petitions:
    if isinstance(petition[10], str):
        sk_datetime = datetime.strptime(petition[10], "%Y-%m-%d %H:%M:%S")  # Adjust format if necessary
    else:
        sk_datetime = petition[10]  # If already a datetime object

    formatted_datetime = sk_datetime.strftime("%d/%m/%Y")

    h += 1
    k = """select * from users where id=%s """ % (petition[1])
    cur.execute(k)
    users = cur.fetchone()
    petition_status = str(petition[11]).strip().lower()
    priority = petition[6]
    # Initialize default values
    status_text = "Unknown"
    progress = 0
    color = "bg-secondary"
    if priority == "High":
        bmm = "warning"
    elif priority == "Urgent":
        bmm = "danger"
    elif priority == "Medium":
        bmm = "info"
    else:
        bmm = "primary"

    # Apply conditions based on status
    if petition_status == "submitted":
        status_text = "Submitted"
        badge = "primary"
        progress = 25
        color = "bg-primary"
    elif petition_status == "processed":
        status_text = "Processed"
        badge = "info"
        progress = 50
        color = "bg-info"
    elif petition_status == "action_taken":
        status_text = "Action Taken"
        badge = "warning"
        progress = 75
        color = "bg-warning"
    elif petition_status == "resolved":
        status_text = "Resolved"
        badge = "success"
        progress = 100
        color = "bg-success"
    else:
        status_text = petition_status.capitalize() if petition_status else "Unknown Status"
        progress = 0

    print(f"""
    <tr>
    <td data-label="ID">{h}</td>
    <td data-label="Added on">{formatted_datetime}</td>
    <td data-label="Name">{petition[2]}</td>
    <td data-label="Email">{petition[3]}</td>
    <td data-label="Address">{users[8]}</td>
    <td data-label="Priority"><span class="badge badge-{bmm}">{priority}</span></td>
    <td data-label="Details">{petition[7]}</td>
    <td data-label="Status"><span class="badge badge-{badge}">{petition_status}</span></td>


    <!-- View More Button -->
    <!-- View More Button -->
<td>
    <button class="btn btn-success animate__animated animate__pulse" 
            data-toggle="modal" 
            data-target="#viewMoreModal_{petition[0]}">
        <i class="fas fa-eye"></i> View More
    </button>
</td>
<td data-label="Delete">
    <form method="POST">
    <input type="hidden" name="petition_id" value="{petition[0]}">
    <input type="hidden" name="user_id" value="{petition[1]}">
    <input type="submit" value="Delete" class="btn btn-danger" name="cancel">
</form>

    </td>

<!-- Stylish Modal -->
<!-- Stylish Modal -->
<div class="modal fade" id="viewMoreModal_{petition[0]}" tabindex="-1" role="dialog" 
     aria-labelledby="viewMoreModalLabel_{petition[0]}" aria-hidden="true">
    <div class="modal-dialog modal-lg modal-dialog-centered" role="document">
        <div class="modal-content shadow-lg rounded animate__animated animate__fadeInDown">

            <!-- Modal Header -->
            <div class="modal-header bg-primary text-white">
                <h5 class="modal-title font-weight-bold" id="viewMoreModalLabel_{petition[0]}">
                    <i class="fas fa-file-alt"></i> Petition Details
                </h5>
                <button type="button" class="close text-white" data-dismiss="modal" aria-label="Close">
                    <span aria-hidden="true">&times;</span>
                </button>
            </div>

            <!-- Modal Body -->
            <div class="modal-body">
                <div class="container">
                    <div class="row">
                        <!-- Left Column -->
                        <div class="col-md-6">
                            <div class="card mb-3 shadow-sm">
                                <div class="card-body">
                                    <h6 class="card-title text-primary">
                                        <i class="fas fa-id-card"></i> Petition Info
                                    </h6>
                                    <p><strong>ID:</strong> {petition[0]}</p>
                                    <p><strong>Category:</strong> {petition[5]}</p>
                                    <p><strong>Priority:</strong> 
                                        <span class="badge badge-{bmm}">{priority}</span>
                                    </p>
                                    <p><strong>Status:</strong> 
                                        <span class="badge badge-{badge}">{petition_status}</span>
                                    </p>
                                </div>
                            </div>

                            <div class="card mb-3 shadow-sm">
                                <div class="card-body">
                                    <h6 class="card-title text-primary">
                                        <i class="fas fa-user"></i> User Details
                                    </h6>
                                    <p><strong>Name:</strong> {petition[2]}</p>
                                    <p><strong>Email:</strong> {petition[3]}</p>
                                    <p><strong>Phone:</strong> {petition[4]}</p>
                                    <p><strong>User ID:</strong> {petition[1]}</p>
                                </div>
                            </div>
                        </div>

                        <!-- Right Column -->
                        <div class="col-md-6">
                            <div class="card mb-3 shadow-sm">
                                <div class="card-body">
                                    <h6 class="card-title text-primary">
                                        <i class="fas fa-file-alt"></i> Petition Details
                                    </h6>
                                    <p class="text-justify">{petition[7]}</p>
                                </div>
                            </div>

                            <div class="card mb-3 shadow-sm">
                                <div class="card-body">
                                    <h6 class="card-title text-primary">
                                        <i class="fas fa-paperclip"></i> Attachment
                                    </h6>
                                    <a href="./petitionAttachments/{petition[8]}" target="_blank" 
                                       class="btn btn-outline-info btn-sm">
                                        <i class="fas fa-paperclip"></i> View Attachment
                                    </a>
                                </div>
                            </div>

                            <div class="card mb-3 shadow-sm">
                                <div class="card-body">
                                    <h6 class="card-title text-primary">
                                        <i class="fas fa-envelope"></i> Tracking & Authority
                                    </h6>
                                    <p><strong>Tracking Preference:</strong> {petition[9]}</p>
                                    <p><strong>Authority Email:</strong> {petition[12]}</p>
                                    <p><strong>Submission Date:</strong> {formatted_datetime}</p>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Modal Footer -->
            <div class="modal-footer">
                <button type="button" class="btn btn-secondary" data-dismiss="modal">
                    <i class="fas fa-times"></i> Close
                </button>
            </div>
        </div>
    </div>
</div>
</tr>
               """)
print("""</tbody>""")
print("""</table>""")
process = form.getvalue("cancel")
pid = form.getvalue("petition_id")
uid = form.getvalue("user_id")

if process and pid:
    try:
        delete_query = "DELETE FROM petitions WHERE id = %s"
        cur.execute(delete_query, (int(pid),))
        con.commit()
        print(f"""
            <script>
                alert("Petition cancelled successfully");
                location.href="./officer_petition_history.py?id={officer_id}";
            </script>
        """)
    except Exception as e:
        print(f"<script>alert('Error deleting petition: {str(e)}');</script>")


print("""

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