"""
AI-Powered Student Performance System
Flask Application Entry Point
"""

import logging
import os

from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_mail import Mail

from config import get_config
from database import init_db

# ── Logging ─────────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

# ── Extensions (created here, initialised in create_app) ─────────────────────
mail = Mail()
jwt = JWTManager()


def create_app(config_class=None):
    app = Flask(__name__)

    # ── Config ────────────────────────────────────────────────────────────────
    if config_class is None:
        config_class = get_config()
    app.config.from_object(config_class)

    # ── CORS ──────────────────────────────────────────────────────────────────
    CORS(app, origins=app.config["CORS_ORIGINS"], supports_credentials=True)

    # ── Extensions ────────────────────────────────────────────────────────────
    mail.init_app(app)
    jwt.init_app(app)

    # ── Database ──────────────────────────────────────────────────────────────
    init_db(app)

    # ── Blueprints ────────────────────────────────────────────────────────────
    from routes.auth import auth_bp
    from routes.student import student_bp
    from routes.teacher import teacher_bp
    from routes.admin import admin_bp
    from routes.chatbot import chatbot_bp
    from routes.feedback import feedback_bp
    from routes.reports import reports_bp

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(student_bp, url_prefix="/api/student")
    app.register_blueprint(teacher_bp, url_prefix="/api/teacher")
    app.register_blueprint(admin_bp, url_prefix="/api/admin")
    app.register_blueprint(chatbot_bp, url_prefix="/api/chatbot")
    app.register_blueprint(feedback_bp, url_prefix="/api/feedback")
    app.register_blueprint(reports_bp, url_prefix="/api/reports")

    # ── Scheduler ─────────────────────────────────────────────────────────────
    from services.scheduler import init_scheduler
    init_scheduler(app)

    # ── Health Check ──────────────────────────────────────────────────────────
    @app.route("/api/health", methods=["GET"])
    def health():
        return jsonify({
            "status": "ok",
            "message": "AI Student Performance System is running",
            "version": "1.0.0"
        }), 200

    # ── JWT Error Handlers ────────────────────────────────────────────────────
    @jwt.unauthorized_loader
    def unauthorized_callback(reason):
        return jsonify({"error": "Unauthorized", "message": reason}), 401

    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        return jsonify({"error": "Token expired", "message": "Please log in again"}), 401

    @jwt.invalid_token_loader
    def invalid_token_callback(reason):
        return jsonify({"error": "Invalid token", "message": reason}), 422

    # ── Global Error Handlers ─────────────────────────────────────────────────
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"error": "Not Found", "message": str(e)}), 404

    @app.errorhandler(500)
    def server_error(e):
        logger.error(f"Internal server error: {e}")
        return jsonify({"error": "Internal Server Error"}), 500

    logger.info("✅ Flask app created successfully.")
    return app
