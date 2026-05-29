from pymongo import MongoClient
from pymongo.database import Database
from app.config.settings import settings
import logging

logger = logging.getLogger(__name__)


class MongoDB:
    client: MongoClient = None
    db: Database = None


mongodb = MongoDB()


def connect_to_mongo():
    """Connect to MongoDB"""
    try:
        mongodb.client = MongoClient(settings.MONGODB_URL)
        mongodb.db = mongodb.client[settings.DATABASE_NAME]
        
        # Test connection
        mongodb.client.admin.command('ping')
        logger.info("Successfully connected to MongoDB")
        
        # Create indexes
        create_indexes()
        
    except Exception as e:
        logger.error(f"Failed to connect to MongoDB: {e}")
        raise


def close_mongo_connection():
    """Close MongoDB connection"""
    try:
        if mongodb.client:
            mongodb.client.close()
            logger.info("MongoDB connection closed")
    except Exception as e:
        logger.error(f"Error closing MongoDB connection: {e}")


def get_database() -> Database:
    """Get database instance"""
    return mongodb.db


def create_indexes():
    """Create database indexes for better performance"""
    try:
        db = mongodb.db
        
        # Users collection indexes
        db.users.create_index("email", unique=True)
        db.users.create_index("createdAt")
        
        # Resumes collection indexes
        db.resumes.create_index("userId")
        db.resumes.create_index("uploadedAt")
        db.resumes.create_index([("userId", 1), ("uploadedAt", -1)])
        
        # Reports collection indexes
        db.reports.create_index("userId")
        db.reports.create_index("createdAt")
        db.reports.create_index([("userId", 1), ("createdAt", -1)])
        db.reports.create_index("atsScore")
        
        logger.info("Database indexes created successfully")
        
    except Exception as e:
        logger.error(f"Error creating indexes: {e}")
