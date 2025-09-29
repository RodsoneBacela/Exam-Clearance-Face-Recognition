Student Clearance & Face Recognition System

A Python-based desktop application to manage student clearance status and automate attendance using facial recognition.

# Overview
This system allows educational institutions to:
Track student clearance status.
Automatically recognize students via webcam.
Generate and maintain attendance records.
Store student details, photos, and clearance status in a database
The GUI is built using Tkinter, and facial recognition is powered by OpenCV.

# Features
Add, update, delete, and search student records.
Capture student photos to create a face dataset.
Train and recognize faces using LBPH (Local Binary Patterns Histogram).
Automatic attendance marking based on recognized faces.
Visual display of student clearance status.
Real-time video feed from webcam.


# System Requirements
Windows, macOS, or Linux
Python 3.10+
Webcam (for face recognition)
MySQL Database (au_clearance)


# Python Environment & Dependencies
Required Python packages:
tkinter (GUI)
Pillow (Image handling)
opencv-python (Video capture)
opencv-contrib-python (Face recognition)
numpy (Array handling)
mysql-connector-python (Database connection)



Step-by-Step Installation

1. Clone the Repository
git remote add origin https://github.com/RodsoneBacela/Exam-Clearance-Face-Recognition.git
cd Exam-Clearance-Face-Recognition

2. Install Dependencies
pip install -r requirements.txt


3. Setup MySQL Database
Ensure MySQL is installed.
Create a new database:
    CREATE DATABASE au_clearance;

Import the provided SQL file (au_clearance.sql) to populate tables:

4. Run the Application
    python app.py


USAGE
Run app.py
    #Login Credential: username: 190235 passowrd:123

1. Add new Students fill the details, and select take photo sample and click on take a picture, it will take 100 pictures samples
2. Go to Face Recognition click on train model, wait till its done
3. Click on Face Detector
