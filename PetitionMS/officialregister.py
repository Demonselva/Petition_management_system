#!C:/Users/selva/AppData/Local/Programs/Python/Python311/python.exe
import os
import re



import cgi, cgitb, pymysql

# Enable debugging
cgitb.enable()

print("Content-type:text/html\r\n\r\n")

# Database connection
con = pymysql.connect(host="localhost", user="root", password="", database="petitionms")
cur = con.cursor()

print("""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>CivicAI | Officer Register</title>
    <link rel="stylesheet" href="https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/css/bootstrap.min.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.1.1/animate.min.css">
    <script src="https://code.jquery.com/jquery-3.3.1.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/popper.js/1.14.7/umd/popper.min.js"></script>
    <script src="https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/js/bootstrap.min.js"></script>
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



    </style>
    <script>
        function generateCaptcha() {
            let chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789";
            let captcha = "";
            for (let i = 0; i < 6; i++) {
                captcha += chars.charAt(Math.floor(Math.random() * chars.length));
            }
            document.getElementById("captchaout").textContent = captcha;
        }

        document.addEventListener("DOMContentLoaded", function() {
            generateCaptcha();

            document.getElementById("adminLoginForm").addEventListener("submit", function(event) {
                event.preventDefault();

                let enteredUsername = document.getElementById("admin-username").value;
                let enteredPassword = document.getElementById("admin-password").value;
                let enteredCaptcha = document.getElementById("captchaInput").value;
                let actualCaptcha = document.getElementById("captchaout").textContent;

                // Admin credentials
                const validUsername = "selva123";
                const validPassword = "selva2003";

                if (enteredUsername !== validUsername || enteredPassword !== validPassword) {
                     alert("Invalid username or password.");
                     return;
                   
                }
               

                if (enteredCaptcha !== actualCaptcha) {
                    alert("Captcha does not match. Please try again.");
                    generateCaptcha();
                    return ;
                }
                 else{
                 alert("Login successful!");
            window.location.href = "./admin_dashboard.py";
                
                }
                

               
            });
        });
        </script>
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark fixed-top">
        <a class="navbar-brand" href="./homepage.py">CivicAI</a>
        <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#navbarNav">
            <span class="navbar-toggler-icon"></span>
        </button>
        <div class="collapse navbar-collapse" id="navbarNav">
            <ul class="navbar-nav ml-auto">
                <li class="nav-item"><a class="nav-link" href="#about">About</a></li>
                <li class="nav-item"><a class="nav-link" href="#services">Services</a></li>
                <li class="nav-item"><a class="nav-link" href="#features">Features</a></li>
                <li class="nav-item dropdown">
                    <a class="nav-link btn btn-success text-white dropdown-toggle btn-custom" href="#" id="registerDropdown" role="button" data-toggle="dropdown" aria-haspopup="true" aria-expanded="false">
                        Register
                    </a>
                    <div class="dropdown-menu" aria-labelledby="registerDropdown">
                        <a class="dropdown-item" href="./officialregister.py">Register as Official</a>
                        <a class="dropdown-item" href="./userregister.py">Register as User</a>
                    </div>
                </li>
                <li class="nav-item"><a class="nav-link btn btn-primary text-white" data-toggle="modal" data-target="#authModal">Login</a></li>
    

            </ul>
        </div>
    </nav>

    """)


print("""

    <section id="officer-registration" class="section bg-white py-5">
    <div class="container">
        <h2 class="text-center mb-4 text-primary fw-bold" style="margin-top:30px;">Officer Registration</h2>
        <div class="row justify-content-center">
            <div class="col-lg-6 col-md-8 col-sm-10">
                <form class="p-4 shadow-lg bg-light rounded border border-primary" method="post" enctype="multipart/form-data">
                
                    <div class="mb-3">
                        <label for="full_name" class="form-label fw-semibold">Full Name</label>
                        <input type="text" class="form-control" id="full_name" name="full_name" placeholder="Enter Full Name" required>
                    </div>
                    <div class="mb-3">
                        <label for="rank" class="form-label fw-semibold">Rank</label>
                        <input type="text" class="form-control" id="rank" name="rank" placeholder="Enter Rank" required>
                    </div>
                    <div class="mb-3">
                        <label for="department" class="form-label fw-semibold">Department</label>
                        <input type="text" class="form-control" id="department" name="department" placeholder="Enter Department" required>
                    </div>
                    <div class="mb-3">
                        <label for="station" class="form-label fw-semibold">Station</label>
                        <input type="text" class="form-control" id="station" name="station" placeholder="Enter Station Name" required>
                    </div>
                    <div class="mb-3">
                        <label for="city" class="form-label fw-semibold">City</label>
                        <input type="text" class="form-control" id="city" name="city" placeholder="Enter City" required>
                    </div>
                    <div class="mb-3">
                        <label for="contact" class="form-label fw-semibold">Contact Number</label>
                        <input type="tel" class="form-control" id="contact" name="contact" placeholder="Enter Contact Number" pattern="\d{10}" required>
                    </div>
                    <div class="mb-3">
                        <label for="email" class="form-label fw-semibold">Email</label>
                        <input type="email" class="form-control" id="email" name="email" placeholder="Enter Email Address" required>
                    </div>
                    <div class="mb-3">
                        <label for="badge_number" class="form-label fw-semibold">Badge Number</label>
                        <input type="text" class="form-control" id="badge_number" name="badge_number" placeholder="Enter Badge Number" required>
                    </div>
                    <div class="mb-3">
                        <label for="aadhar_number" class="form-label fw-semibold">Aadhar Number</label>
                        <input type="text" class="form-control" id="aadhar_number" name="aadhar_number" placeholder="Enter 12-digit Aadhar Number" pattern="\d{12}" required>
                    </div>
                    <div class="mb-3 text-center">
                        <label for="profile-pic" class="form-label fw-semibold">Profile Picture</label>
                        <input type="file" class="form-control" id="profile-pic"   name="profile-pic" required>
                    </div>
                    <div class="mb-3 text-center">
                        <label for="id-pic" class="form-label fw-semibold">officer ID card</label>
                        <input type="file" class="form-control" id="id-pic"   name="id-pic" required>
                    </div>
                    
                    <div class="text-center">
                        <input type="submit" class="btn btn-primary w-100 fw-bold" name="register" value="Register">
                    </div>
                </form>
            </div>
        </div>
    </div>
</section>

        """)

form = cgi.FieldStorage()


full_name = form.getvalue("full_name")
rank = form.getvalue("rank")
department = form.getvalue("department")
station = form.getvalue("station")
city = form.getvalue("city")
contact = form.getvalue("contact")
email = form.getvalue("email")
badge_number = form.getvalue("badge_number")
aadhar_number = form.getvalue("aadhar_number")

k="""select badge_number from officials"""
cur.execute(k)
officer=cur.fetchone()
k="""select  from officials"""

profile_pic = form["profile-pic"] if "profile-pic" in form else None
id_pic = form["id-pic"] if "id-pic" in form else None

submit = form.getvalue("register")

pattern = r"^[a-zA-Z0-9._%+-]+@gmail\.com$"

if submit:
    if badge_number not in officer :
        if re.match(pattern, email):
            if profile_pic.filename and id_pic.filename:
                fn = os.path.basename(profile_pic.filename)
                open("officialprofile/" + fn, "wb").write(profile_pic.file.read())
                fnn = os.path.basename(id_pic.filename)
                open("officerid/" + fn, "wb").write(id_pic.file.read())

                sql = """
                        INSERT INTO officials ( full_name, rank, department, station, city, contact, email, badge_number, aadhar_number,profile,officer_id_card )
                        VALUES ( %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """
                cur.execute(sql, (
                 full_name, rank, department, station, city, contact, email, badge_number, aadhar_number,fn,fnn))
                con.commit()

                print("""
                <script>
                    alert("Registration successful!");
                    window.location.href = "./homepage.py";  // Redirect to login page
                </script>
                """)

        else:

            print("""
        <script>
            alert("Enter a valid Gmail address!");
            window.history.back();
        </script>
        """)

    else:

        print("""
        <script>
            alert("entered duplicate badge number");
            window.history.back();
        </script>
        """)

print("""
<section id="about" class="section bg-light">
        <div class="container">
            <h2 class="text-center">About Us</h2>
            <p class="text-center">CivicAI is a technology-driven platform dedicated to revolutionizing public service management. Our mission is to enhance 
                 governance efficiency through AI-driven automation, ensuring transparency, accountability, and seamless citizen engagement.</p>
        </div>
    </section>
    <section id="services" class="section services">
        <div class="container">
            <h2 class="text-center">Our Services</h2>
            <div class="row">
                <div class="col-md-4">
                    <div class="card p-4 shadow-lg">
                        <img src="./homepage/pic1.webp" alt="AI-powered Petition Analysis">
                        <h4>AI-powered Petition Analysis</h4>
                        <p>Automatically classify and prioritize petitions based on urgency and category.</p>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="card p-4 shadow-lg">
                        <img src="./homepage/Ai.avif" alt="Automated Grievance Tracking">
                        <h4>Automated Grievance Tracking</h4>
                        <p>Real-time tracking of petition status with automatic updates and notifications.</p>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="card p-4 shadow-lg">
                        <img src="./homepage/pic2.jpg" alt="Data-driven Insights">
                        <h4>Data-driven Insights</h4>
                        <p>Comprehensive analytics and visualizations to enhance decision-making.</p>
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

    <!-- Team Section -->
    <section id="team" class="section bg-white">
        <div class="container">
            <h2 class="text-center">Meet Our Team</h2>
            <p class="text-center">The brilliant minds behind CivicAI.</p>

            <div class="row">
                <div class="col-md-3">
                    <div class="team-card">
                        <img src="./homepage/selvakumar.png" alt="Teammate 1">
                        <h5>Selva Kumar</h5>
                        <p>AI & Backend Developer</p>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="team-card">
                        <img src="./homepage/pp2459.jpg" alt="Teammate 2">
                        <h5>J Majala Jindo</h5>
                        <p>Frontend Developer</p>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="team-card">
                        <img src="./homepage/johnajay.jpeg" alt="Teammate 3">
                        <h5>J John Ajay</h5>
                        <p>Data Scientist</p>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="team-card">
                        <img src="./homepage/muthuramya.jpeg" alt="Teammate 4">
                        <h5>S Muthu Ramya</h5>
                        <p>Team Assist</p>
                    </div>
                </div>
            </div>

            <div class="text-center mt-4">
                <h3>Project Guide</h3>
                <div class="team-card guide">
                    <img src="./homepage/jeevitha.jpeg" alt="Project Guide">
                    <h5>Mrs.Jeevitha</h5>
                    <p>Mentor & Technical Advisor</p>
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
    <div class="modal fade" id="authModal" tabindex="-1" role="dialog" aria-hidden="true">
            <div class="modal-dialog modal-dialog-centered" role="document">
                <div class="modal-content">
                    <div class="modal-header">
                        <h5 class="modal-title" id="authModalLabel">Login / Register</h5>
                        <button type="button" class="close" data-dismiss="modal" aria-label="Close">
                            <span aria-hidden="true">&times;</span>
                        </button>
                    </div>
                    <div class="modal-body">
                        <ul class="nav nav-pills nav-justified mb-3" id="pills-tab" role="tablist">
                            <li class="nav-item">
                                <a class="nav-link active" id="pills-login-tab" data-toggle="pill" href="#pills-login" role="tab">User</a>
                            </li>
                            <li class="nav-item">
                                <a class="nav-link" id="pills-register-tab" data-toggle="pill" href="#pills-officer" role="tab">Officer</a>
                            </li>
                            <li class="nav-item">
                                <a class="nav-link" id="pills-admin-tab" data-toggle="pill" href="#pills-admin" role="tab">Admin</a>
                            </li>
                        </ul>
                        <div class="tab-content" id="pills-tabContent">
                            <div class="tab-pane fade show active" id="pills-login" role="tabpanel">
                                <form method="post">
                                    <div class="form-group">
                                        <label>Email</label>
                                        <input type="email" class="form-control" placeholder="Enter email" name="useremail">
                                    </div>
                                    <div class="form-group">
                                        <label>Password</label>
                                        <input type="password" class="form-control" placeholder="Password" name="userpsw">
                                    </div>
                                    <input type="submit" class="btn btn-primary btn-block" value="Login" name="usersubmit">
                                </form>
                            </div>
                            <div class="tab-pane fade" id="pills-officer" role="tabpanel">
                                <form method="post">
                                    <div class="form-group">
                                        <label>Email</label>
                                        <input type="email" class="form-control" placeholder="Enter email" name="offemail">
                                    </div>
                                    <div class="form-group">
                                        <label>Password</label>
                                        <input type="password" class="form-control" placeholder="Password" name="offpsw">
                                    </div>
                                    <input type="submit" class="btn btn-primary btn-block" value="Login" name="offsubmit">
                                </form>
                            </div>
                            <div class="tab-pane fade" id="pills-admin" role="tabpanel">
                                <form id="adminLoginForm">
                                    <div class="form-group">
                                        <label for="admin-username">username</label>
                                        <input type="text" class="form-control" placeholder="Enter email" id="admin-username" name="adminuser">
                                    </div>
                                    <div class="form-group">
                                        <label for="admin-password">Password</label>
                                        <input type="password" class="form-control" id="admin-password" placeholder="Password" name="adminpsw">
                                    </div>
                                    <div class="form-group">
                                        <label for="captchaInput" >captcha</label>
                                        <p id="captchaout"></p>
                                        <input type="text" class="form-control" placeholder="captcha" id="captchaInput" style="border:none;">
                                    </div>
                                    <button type="submit" class="btn btn-primary">Login</button>
                                </form>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        """)

print("""
</body>
</html>

""")

user_email = form.getvalue("useremail")
user_password = form.getvalue("userpsw")
user_submit = form.getvalue("usersubmit")

# Officer Registration Inputs
officer_email = form.getvalue("offemail")
officer_password = form.getvalue("offpsw")
officer_submit = form.getvalue("offsubmit")

if user_submit:
    if user_email and user_password:
        if re.match(pattern, user_email):
            cur.execute("SELECT * FROM users WHERE email = %s AND PASSWORD = %s", (user_email, user_password))
            user_result = cur.fetchone()

            if user_result:
                print(f"""
                    <script>
                        alert("User Login Successful!");
                        window.location.href = "user_home_page.py?id={user_result[0]}"; 
                    </script>
                    """)
            else:
                print("""
                    <script>
                        alert("Invalid User Credentials!");
                        window.history.back();
                    </script>
                    """)
        else:
            print("""
                <script>
                    alert("Enter a valid Gmail address!");
                    window.history.back();
                </script>
                """)
    else:
        print("""
            <script>
                alert("All fields are required!");
                window.history.back();
            </script>
            """)

if officer_submit:
    if officer_email and officer_password:
        if re.match(pattern, officer_email):
            # Check if officer email already exists
            cur.execute("SELECT * FROM officials WHERE email = %s AND password = %s", (officer_email,officer_password,))
            existing_officer = cur.fetchone()

            if existing_officer:
                print("""
                               <script>
                                   alert("officer Login Successful!");
                                   window.location.href = "homepage.py"; 
                               </script>
                               """)
            else:
                print("""
                               <script>
                                   alert("Invalid User Credentials!");
                                   window.history.back();
                               </script>
                               """)
        else:
            print("""
                           <script>
                               alert("Enter a valid Gmail address!");
                               window.history.back();
                           </script>
                           """)
    else:
        print("""
               <script>
                   alert("All fields are required!");
                   window.history.back();
               </script>""")
