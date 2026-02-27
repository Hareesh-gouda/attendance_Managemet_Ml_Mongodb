from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
from dotenv import load_dotenv
import os
from datetime import datetime

load_dotenv()

app = Flask(__name__)

# MongoDB Connection
client = MongoClient(os.getenv("MONGO_URI"))
db = client["attendance_db"]
students_collection = db["students"]
attendance_collection = db["attendance"]

# Home Page
@app.route("/")
def index():
    students = list(students_collection.find())
    return render_template("index.html", students=students)

# Add Student
@app.route("/add_student", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        student = {
            "name": request.form["name"],
            "usn": request.form["usn"],
            "department": request.form["department"],
            "year": request.form["year"],
            "section": request.form["section"]
        }
        students_collection.insert_one(student)
        return redirect("/")
    return render_template("add_student.html")

# Mark Attendance
@app.route("/mark_attendance/<student_id>", methods=["POST"])
def mark_attendance(student_id):
    attendance = {
        "student_id": student_id,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "status": request.form["status"]
    }
    attendance_collection.insert_one(attendance)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)