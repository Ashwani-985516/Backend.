# AI Student Performance System - API Documentation

This backend is built with Flask and MongoDB. It uses JWT for authentication.

**Base URL:** `http://localhost:5000`

---

## 1. Authentication
All routes except login/register require an `Authorization: Bearer <token>` header.

- **Register**: `POST /api/auth/register`
- **Login**: `POST /api/auth/login`
- **Current User**: `GET /api/auth/me`

## 2. Student Dashboard
- **View Records**: `GET /api/student/records`
- **Add Record**: `POST /api/student/records` (Marks, Attendance, Subject)
- **AI Insights**: `GET /api/student/insights` (Returns ML predictions & Gemini recommendations)

## 3. Teacher Dashboard
- **List Students**: `GET /api/teacher/students`
- **Student Records**: `GET /api/teacher/student/<student_id>/records`
- **Provide Feedback**: `POST /api/teacher/student/<student_id>/feedback` (Auto-analyzes sentiment)

## 4. Admin Dashboard
- **System Overview**: `GET /api/admin/overview` (Total counts and health)

---

## Demo Credentials
Use these to test the frontend:
- **Admin**: `admin@demo.com` / `admin123`
- **Teacher**: `teacher@demo.com` / `teacher123`
- **Student**: `student@demo.com` / `student123`

## Setup Instructions for Frontend Dev:
1. Install Python 3.10+.
2. Create venv: `python -m venv .venv`
3. Install dependencies: `pip install -r requirements.txt`
4. Run server: `python run.py`
