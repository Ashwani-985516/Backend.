"""
Student Dashboard Routes
"""
from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.academic_records import get_student_records, add_academic_record
from models.users import get_user_by_id
from services.ml_service import predict_future_performance
from services.llm_service import generate_student_insights

student_bp = Blueprint("student", __name__)

def is_student(user):
    return user and user.get("role") == "student"

@student_bp.route("/records", methods=["GET"])
@jwt_required()
def get_records():
    """Get all academic records for the logged-in student."""
    user_id = get_jwt_identity()
    user = get_user_by_id(user_id)
    
    if not is_student(user):
        return jsonify({"error": "Unauthorized. Only students can view their records here."}), 403
        
    records = get_student_records(user_id)
    return jsonify({"records": records}), 200

@student_bp.route("/records", methods=["POST"])
@jwt_required()
def add_record():
    """Allow students to manually input their data (e.g. self-study hours/marks if permitted)"""
    user_id = get_jwt_identity()
    user = get_user_by_id(user_id)
    
    if not is_student(user):
        return jsonify({"error": "Unauthorized"}), 403
        
    data = request.get_json(silent=True) or {}
    subject = data.get("subject")
    marks = data.get("marks")
    total_marks = data.get("total_marks")
    attendance_percent = data.get("attendance_percent")
    
    if subject is None or marks is None or total_marks is None or attendance_percent is None:
        return jsonify({"error": "Missing required fields"}), 400

    try:
        marks = float(marks)
        total_marks = float(total_marks)
        attendance_percent = float(attendance_percent)
    except (TypeError, ValueError):
        return jsonify({"error": "Marks, total marks, and attendance must be numeric"}), 400

    if total_marks <= 0:
        return jsonify({"error": "Total marks must be greater than zero"}), 400

    if marks < 0 or marks > total_marks:
        return jsonify({"error": "Marks must be between zero and total marks"}), 400

    if attendance_percent < 0 or attendance_percent > 100:
        return jsonify({"error": "Attendance percent must be between 0 and 100"}), 400

    record = add_academic_record(user_id, subject, marks, total_marks, attendance_percent)
    return jsonify({"message": "Record added", "record": record}), 201

@student_bp.route("/insights", methods=["GET"])
@jwt_required()
def get_insights():
    """
    Get AI-generated insights and predictive performance trends.
    """
    user_id = get_jwt_identity()
    user = get_user_by_id(user_id)
    
    if not is_student(user):
        return jsonify({"error": "Unauthorized"}), 403
        
    records = get_student_records(user_id)
    
    # 1. ML Prediction
    ml_data = predict_future_performance(records)
    
    # 2. LLM Personalized Insights
    ai_recommendations = generate_student_insights(records)
    
    insights = {
        "predicted_performance": ml_data.get("trend", "N/A"),
        "predicted_score": ml_data.get("prediction"),
        "risk_level": "Low" if ml_data.get("trend") == "Improving" else "High" if ml_data.get("trend") == "Declining" else "Medium",
        "ai_advice": ai_recommendations
    }
    
    return jsonify({
        "insights": insights, 
        "total_records": len(records), 
        "ml_data": ml_data
    }), 200
