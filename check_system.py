"""
System Integrity Check
Run this to verify that all components of the AI Student Performance System are working.
"""
import os
import sys
from flask import Flask

def run_check():
    print("="*50)
    print("   AI STUDENT PERFORMANCE SYSTEM - INTEGRITY CHECK")
    print("="*50)

    # 1. Check Directory Structure
    print("\n[1/3] Checking File Structure...")
    required_files = [
        "app.py", "run.py", "database.py", "config.py",
        "models/users.py", "routes/student.py", "services/ml_service.py"
    ]
    
    missing = []
    for f in required_files:
        if os.path.exists(f):
            print(f"  OK: {f}")
        else:
            print(f"  MISSING: {f}")
            missing.append(f)
    
    if missing:
        print(f"FAILED: {len(missing)} files are missing.")
    else:
        print("SUCCESS: File structure is complete.")

    # 2. Check Database Connection
    print("\n[2/3] Checking MongoDB Connection...")
    try:
        from config import get_config
        from database import init_db, get_db
        
        app = Flask("check")
        app.config.from_object(get_config())
        
        init_db(app)
        db = get_db()
        print(f"  OK: Connected to database '{db.name}'")
        
        # 3. Check Data
        print("\n[3/3] Checking Demo Data...")
        user_count = db.users.count_documents({})
        student_count = db.users.count_documents({"role": "student"})
        record_count = db.academic_records.count_documents({})
        
        print(f"  Users in DB: {user_count}")
        print(f"  Students: {student_count}")
        print(f"  Academic Records: {record_count}")
        
        if user_count > 0:
            print("SUCCESS: Database contains data and is working perfectly.")
        else:
            print("WARNING: Database is connected but empty. Run setup_demo.py to add data.")

    except Exception as e:
        print(f"  FAILED: Could not connect to database. Error: {e}")

    print("\n" + "="*50)
    print("CHECK COMPLETE")
    print("="*50)

if __name__ == "__main__":
    run_check()
