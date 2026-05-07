from pymongo import MongoClient, ASCENDING, DESCENDING
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
import logging

logger = logging.getLogger(__name__)

_client = None
_db = None


def init_db(app):
    """Initialize MongoDB connection and attach to app."""
    global _client, _db
    try:
        _client = MongoClient(
            app.config["MONGO_URI"],
            serverSelectionTimeoutMS=5000,
            connectTimeoutMS=5000,
        )
        # Verify connection
        _client.admin.command("ping")
        _db = _client[app.config["MONGO_DB_NAME"]]
        app.db = _db
        logger.info(f"✅ MongoDB connected: {app.config['MONGO_DB_NAME']}")
        _create_indexes(_db)
    except (ConnectionFailure, ServerSelectionTimeoutError) as e:
        logger.error(f"❌ MongoDB connection failed: {e}")
        raise


def get_db():
    """Return the active database instance."""
    global _db
    if _db is None:
        raise RuntimeError("Database not initialized. Call init_db(app) first.")
    return _db


def _create_indexes(db):
    """Create required indexes for performance."""
    # Users
    db.users.create_index([("email", ASCENDING)], unique=True)
    db.users.create_index([("role", ASCENDING)])

    # Academic Records
    db.academic_records.create_index([("student_id", ASCENDING)])
    db.academic_records.create_index([("student_id", ASCENDING), ("subject", ASCENDING)])
    db.academic_records.create_index([("created_at", DESCENDING)])

    # Feedback
    db.feedback.create_index([("student_id", ASCENDING)])
    db.feedback.create_index([("created_at", DESCENDING)])

    # Chat History
    db.chat_history.create_index([("user_id", ASCENDING)])
    db.chat_history.create_index([("created_at", DESCENDING)])

    # Reports
    db.reports.create_index([("student_id", ASCENDING)])
    db.reports.create_index([("generated_at", DESCENDING)])

    logger.info("✅ MongoDB indexes created.")
