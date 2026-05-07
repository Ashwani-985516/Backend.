"""
Demo Setup Script
This script populates the database with an Admin, a Teacher, and a Student,
along with some sample academic records to demonstrate dashboard functionality.
"""
import os
import sys
from flask import Flask
from config import get_config
from database import init_db, get_db
from models.users import create_user
from models.academic_records import add_academic_record
from models.feedback import add_feedback

def setup_demo():
    app = Flask(__name__)
    config = get_config()
    app.config.from_object(config)
    
    with app.app_context():
        try:
            init_db(app)
            db = get_db()
            
            print("Cleaning up existing demo data...")
            db.users.delete_many({"email": {"$in": ["admin@demo.com", "teacher@demo.com", "student@demo.com"]}})
            
            print("Creating demo users...")
            admin, _ = create_user("System Admin", "admin@demo.com", "admin123", "admin")
            teacher, _ = create_user("John Teacher", "teacher@demo.com", "teacher123", "teacher")
            student, _ = create_user("Jane Student", "student@demo.com", "student123", "student")
            
            if not student or not teacher:
                print("Error: Could not create demo users.")
                return

            print(f"Demo Users Created:")
            print(f" - Admin: admin@demo.com / admin123")
            print(f" - Teacher: teacher@demo.com / teacher123")
            print(f" - Student: student@demo.com / student123")

            student_id = student["_id"]
            teacher_id = teacher["_id"]

            print("Adding sample academic records...")
            subjects = ["Mathematics", "Physics", "Computer Science"]
            for sub in subjects:
                add_academic_record(student_id, sub, 85, 100, 92, "Excellent progress.")
                add_academic_record(student_id, sub, 78, 100, 88, "Good effort.")
                add_academic_record(student_id, sub, 92, 100, 95, "Top of the class.")

            print("Adding sample feedback...")
            add_feedback(student_id, teacher_id, "Jane is performing exceptionally well in logic and problem solving.", 0.8, "Positive")
            add_feedback(student_id, teacher_id, "Needs to focus slightly more on documentation for CS projects.", 0.2, "Neutral")

            print("\nDemo setup complete! You can now log in and test the dashboards.")
            
        except Exception as e:
            print(f"Error during demo setup: {e}")

if __name__ == "__main__":
    setup_demo()
