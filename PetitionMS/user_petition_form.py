#!C:/Users/selva/AppData/Local/Programs/Python/Python311/python.exe
import datetime
import os
import re
import smtplib
import pickle
from email import encoders
from email.mime.base import MIMEBase

import fitz
import pdfkit
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from sklearn.feature_extraction.text import TfidfVectorizer



import cgi, cgitb, pymysql

# Enable debugging
cgitb.enable()

print("Content-type:text/html\r\n\r\n")

# Database connection
con = pymysql.connect(host="localhost", user="root", password="", database="petitionms")
cur = con.cursor()

form = cgi.FieldStorage()
user_id = form.getvalue("id")


p="""select * from users where id=%s"""%(user_id)
cur.execute(p)
user=cur.fetchone()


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
    <div class="container mt4" >
        <div class="row">
            <div class="col-md-4">
                <div class="card text-center" style="margin-top:70px;" >
                    <div class="card-body"  >
                        <i class="fas fa-file-alt icon"></i>
                        <h5 ><a href="./user_petition_form.py?id={user_id}" class="card-title text-white">Submit Petition</a></h5>
                        <p class="card-text">File a new petition online.</p>
                    </div>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card text-center"  style="margin-top:70px;" >
                    <div class="card-body" >
                        <i class="fas fa-search icon"></i>
                        <h5 ><a href="./user_Track_page.py?id={user_id}" class="card-title text-white">Track My Petition</a></h5>
                        <p class="card-text">Check the status of your petition.</p>
                    </div>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card text-center" style="margin-top:70px;">
                    <div class="card-body"  >
                        <i class="fas fa-map-marker-alt icon"></i>
                       <h5><a href="./user_nearby_page.py?id={user_id}" class="card-title text-white">Nearby Police Station & Court</a></h5>
                        <p class="card-text">Find legal help near you.</p>
                    </div>
                </div>
            </div>
        </div>
    </div>

""")
print(f"""



    <div class="container mt-4">
        <form  method="post" enctype="multipart/form-data" class="p-4 border rounded">
            <div class="form-group">
                <label for="name">Full Name:</label>
                <input type="text" class="form-control" id="name" name="name" required>
            </div>
            <div class="form-group">
                <label for="email">Email:</label>
                <input type="email" class="form-control" id="email" name="email" required>
            </div>
            <div class="form-group">
                <label for="phone">Phone Number:</label>
                <input type="tel" class="form-control" id="phone" name="phone" required>
            </div>
            <div class="form-group">
                <label for="category">Petition Category:</label>
                <select class="form-control" id="category" name="category" required>
                    <option value="">Select Category</option>
                    <option value="Theft">Theft</option>
                    <option value="Harassment">Harassment</option>
                    <option value="Public Nuisance">Public Nuisance</option>
                    <option value="Corruption">Corruption</option>
                    <option value="Infrastructure Issue">Infrastructure Issue</option>
                    <option value="Other">Other</option>
                </select>
            </div>
            <div class="form-group">
                <label for="priority">Priority Level:</label>
                <select class="form-control" id="priority" name="priority" required>
                    <option value="Low">Low</option>
                    <option value="Medium">Medium</option>
                    <option value="High">High</option>
                    <option value="Urgent">Urgent</option>
                </select>
            </div>
            <div class="form-group">
                <label for="details">Petition Details:</label>
                <textarea class="form-control" id="details" name="details" rows="5" required></textarea>
            </div>
            <div class="form-group">
                <label for="attachment">Upload Supporting Document (optional):</label>
                <input type="file" class="form-control-file" id="attachment" name="attachment">
            </div>
            <div class="form-group">
                <label for="tracking">Receive Status Updates:</label>
                <select class="form-control" id="tracking" name="tracking" required>
                    <option value="Email">Email</option>
                    <option value="SMS">SMS</option>
                    <option value="Both">Both</option>
                </select>
                
            </div>
            <input type="hidden"  value="{user_id}" name="uid">
            <input type="submit" class="btn btn-primary" value="Submit Petition" name="submit">
        </form>
    </div>
    """)
name = form.getvalue("name")
uid = form.getvalue("uid")
email = form.getvalue("email")
phone = form.getvalue("phone")
category = form.getvalue("category")
priority = form.getvalue("priority")
details = form.getvalue("details")
tracking = form.getvalue("tracking")

# Handle File Upload
file_item = form["attachment"]if "attachment" in form else None
submit=form.getvalue("submit")
pattern = r"^[a-zA-Z0-9._%+-]+@gmail\.com$"


model_path = "petition_classifier.pkl"
vectorizer_path = "tfidf_vectorizer.pkl"

with open(model_path, "rb") as model_file, open(vectorizer_path, "rb") as vec_file:
    model = pickle.load(model_file)
    vectorizer = pickle.load(vec_file)


def classify_petition(petition_text):
    category_pred = petition_text

    authority_mapping = {
        "Theft": "johnajai2005@gmail.com",
        "Harassment": "majalajindo10@gmail.com",
        "Public Nuisance": "majalajindo10@gmail.com",
        "Corruption": "suganesh1012@gmail.com",
        "Infrastructure Issue": "selvakumar979181@gmail.com",
        "Other": "nithishprabha07@gmail.com",
    }

    return category_pred, authority_mapping.get(category_pred, "nithishprabha07@gmail.com")


def send_authority_email(user_email, user_name, authority_email, petition_text):
    """ Sends email to the respective authority with petition details. """

    sender_email = "demonselva.doc@gmail.com"
    sender_password = "cnyi dizv liby rlne"

    subject = "New Petition Submission"

    # Define the body for each priority level
    body = f"""
    Dear Authority,

    A new petition has been submitted by {user_name}. Please find the details below:

    Petition Details:
    - User Email: {user_email}
    - Petition Text: {petition_text}

    Kindly take necessary action.
    Regards,
    Petition Management System
    """

    # Modify the email body based on the priority level
    if priority == "Low":
        body = f"""
        Dear Authority,

        A new petition has been submitted by {user_name}. Please find the details below:

        Petition Details:
        - User Email: {user_email}
        - Petition Text: {petition_text}

        Priority: Low (Green)

        Kindly take necessary action.
        Regards,
        Petition Management System
        """
    elif priority == "Medium":
        body = f"""
        Dear Authority,

        A new petition has been submitted by {user_name}. Please find the details below:

        Petition Details:
        - User Email: {user_email}
        - Petition Text: {petition_text}

        Priority: Medium (Orange)

        Kindly take necessary action.
        Regards,
        Petition Management System
        """
    elif priority == "High":
        body = f"""
        Dear Authority,

        A new petition has been submitted by {user_name}. Please find the details below:

        Petition Details:
        - User Email: {user_email}
        - Petition Text: {petition_text}

        Priority: High (Red)

        Kindly take necessary action.
        Regards,
        Petition Management System
        """
    elif priority == "Urgent":
        body = f"""
         Dear Authority,

    A new petition has been submitted by {user_name}. Please find the details below:

    Petition Details:
    - User Email: {user_email}
    - Petition Text: {petition_text}

    

    Kindly take necessary action.

    Regards,
    Petition Management System
        """


    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = authority_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, authority_email, msg.as_string())
        server.quit()
        print("<script>alert('Petition registered and sent to the relevant authority!');</script>")
    except Exception as e:
        print(f"<script>alert('Petition registered, but email to authority failed: {str(e)}');</script>")


def generate_petition_pdf(name, email, phone, category, priority, tracking, details, file_path):
    """Generates a PDF file with the petition details using PyMuPDF (fitz)."""

    # Ensure the directory exists
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    # Create a new PDF document
    doc = fitz.open()
    page = doc.new_page()  # Add a new page

    # Define text content
    content = f"""
                                  Petition Submission Receipt
                            
                                   Tamil Nadu Government
                             Department of {category} Department

Petitioner's Details:
Name: {name}
Email: {email}
Phone: {phone}
Category: {category}
Priority: {priority}
Tracking Preference: {tracking}

Subject of the Petition:
    {details}

Description:

I, {name}, a resident of [Address], hereby submit this petition to the Tamil Nadu Government
with a  request to  address the  issue of {category} in   our locality .   The issue involves 
details of the issue] and has been affecting the public in the following ways.

This issue has resulted in uncomfortablness, which is detrimental to the overall well-being of
the people in the area. Several attempts have been   made to   resolve this    matter, but no
significant action has been taken so far.

Action Requested:
Therefore, I request the Tamil Nadu Government to take immediate action to the problem:

 


Additional Details:
This issue has been ongoing , and it is affecting. Despite previous efforts to address the matter 
through informal means, no resolution has been reached.

I kindly request the authorities to review this matter at the earliest and take the necessary 
steps to ensure that the issue is resolved promptly.

Petitioner’s Signature:

Date: 

    """

    # Insert text into the PDF
    page.insert_text((50, 50), content, fontsize=12, color=(0, 0, 0))

    # Save the PDF
    doc.save(file_path)
    doc.close()

def send_email(user_email, user_name, phone, category, priority, tracking, details):
    """ Sends an email with petition details and attached PDF. """

    sender_email = "demonselva.doc@gmail.com"  # Replace with your Gmail ID
    sender_password = "cnyi dizv liby rlne"  # Ensure you're using a Gmail App Password

    subject = "Petition Submission Confirmation"
    body = f"""
    Dear {user_name},

    Thank you for submitting your petition. We have received your request and it is currently being processed. 
    You will be notified once there are updates on your petition.

    Petition Details:
    - Category: {category}
    - Priority: {priority}
    - Tracking Preference: {tracking}
    -details :{details}

    Regards,
    Petition Management Team
    """

    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = user_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    # Generate and attach the petition PDF using fitz
    pdf_path = f"./petition_receipts/{user_name}_petition.pdf"
    generate_petition_pdf(user_name, user_email, phone, category, priority, tracking, details, pdf_path)

    # Check if PDF was generated
    if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 0:
        try:
            with open(pdf_path, "rb") as attachment:
                part = MIMEBase("application", "octet-stream")
                part.set_payload(attachment.read())
                encoders.encode_base64(part)
                part.add_header("Content-Disposition", f"attachment; filename={os.path.basename(pdf_path)}")
                msg.attach(part)
        except Exception as e:
            print(f"Error attaching PDF: {str(e)}")
    else:
        print("PDF generation failed or file is empty, sending email without attachment.")
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, user_email, msg.as_string())
        server.quit()
        print("<script>alert('Petition registered and email sent!');</script>")
    except Exception as e:
        print(f"<script>alert('Petition registered, but email failed: {str(e)}');</script>")

if submit:
    if re.match(pattern, email):
        if file_item.filename:
            attachments = os.path.basename(file_item.filename)
            open("petitionAttachments/" + attachments, "wb").write(file_item.file.read())

            category, authority_email = classify_petition(category)

            query = """
                        INSERT INTO petitions (user_id,name, email, phone, category, priority, details, attachment_path, tracking_preference,authority_email) 
                        VALUES (%s,%s, %s, %s, %s, %s, %s, %s, %s,%s)
                        """
            cur.execute(query, (uid, name, email, phone, category, priority, details, attachments, tracking,authority_email))

            con.commit()
            print(
                f""""<script>alert('Petition registered and email sent!');window.location.href = "./user_petition_form.py?id={user_id}";</script>""")

            send_authority_email(email, name, authority_email, details)
            send_email(email, name,phone, category, priority, tracking, details)

    else:
        print("""
        <script>
            alert("Enter a valid Gmail address!");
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