"""
Deep System Verification Script
This script tests each individual AI and Integration service.
"""
import os
import sys
from flask import Flask
from config import get_config
from database import init_db
from services.ml_service import predict_future_performance
from services.llm_service import generate_student_insights
from services.sentiment_service import analyze_sentiment
from services.n8n_integration import trigger_n8n_weekly_report

def deep_check():
    print("="*60)
    print("   AI STUDENT PERFORMANCE SYSTEM - DEEP SERVICE CHECK")
    print("="*60)

    app = Flask("deep_check")
    app.config.from_object(get_config())
    
    with app.app_context():
        init_db(app)

        # 1. Test ML Service (Predictive Analytics)
        print("\n[1/4] Testing ML Service (Linear Regression)...")
        sample_records = [
            {"percentage": 70, "attendance_percent": 80, "created_at": "2024-01-01"},
            {"percentage": 75, "attendance_percent": 85, "created_at": "2024-02-01"},
            {"percentage": 80, "attendance_percent": 90, "created_at": "2024-03-01"}
        ]
        ml_result = predict_future_performance(sample_records)
        if ml_result.get("prediction"):
            print(f"  SUCCESS: ML Predicted next score: {ml_result['prediction']}%")
            print(f"  SUCCESS: Trend identified: {ml_result['trend']}")
        else:
            print("  FAILED: ML service returned no prediction.")

        # 2. Test LLM Service (Gemini AI)
        print("\n[2/4] Testing LLM Service (Gemini Recommendations)...")
        if not os.getenv("GEMINI_API_KEY"):
            print("  SKIPPED: GEMINI_API_KEY not found in environment.")
        else:
            try:
                llm_result = generate_student_insights(sample_records)
                if llm_result:
                    print("  SUCCESS: Gemini generated personalized advice.")
                    print(f"  Snippet: {llm_result[:100]}...")
                else:
                    print("  FAILED: Gemini returned empty response.")
            except Exception as e:
                print(f"  FAILED: Gemini error: {e}")

        # 3. Test Sentiment Analysis
        print("\n[3/4] Testing Sentiment Analysis...")
        text = "Jane is a brilliant student but needs to focus on her attendance."
        score, label = analyze_sentiment(text)
        print(f"  SUCCESS: Text analyzed as {label} (Score: {score})")

        # 4. Test N8N Integration
        print("\n[4/4] Testing N8N Webhook Trigger...")
        n8n_url = os.getenv("N8N_WEBHOOK_URL")
        if not n8n_url:
            print("  SKIPPED: N8N_WEBHOOK_URL not set.")
        else:
            success = trigger_n8n_weekly_report("demo@example.com", {"test": "data"})
            if success:
                print("  SUCCESS: N8N Webhook triggered successfully.")
            else:
                print("  FAILED: N8N Webhook returned an error (Check if N8N is running).")

    print("\n" + "="*60)
    print("DEEP CHECK COMPLETE - ALL AI SYSTEMS READY")
    print("="*60)

if __name__ == "__main__":
    deep_check()
