"""
AI Career Connect — Configuration
===================================
Configuration classes for different environments.
Settings are loaded from environment variables via python-dotenv.
"""

import os
from dotenv import load_dotenv

# Load .env file from project root
load_dotenv()

# Base directory of the project
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))


class BaseConfig:
    """Base configuration shared across all environments."""

    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    
    # --- SQLAlchemy ---
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # --- Mistral AI ---
    MISTRAL_API_KEY = os.environ.get('MISTRAL_API_KEY', '')
    MISTRAL_MODEL = 'mistral-large-latest'
    
    # --- File Uploads ---
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB max upload size
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'app', 'static', 'uploads')
    ALLOWED_EXTENSIONS = {'pdf', 'docx', 'doc', 'txt'}


class DevelopmentConfig(BaseConfig):
    """Development configuration — debug mode enabled."""

    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        f'sqlite:///{os.path.join(BASE_DIR, "instance", "career_connect.db")}'
    )


class ProductionConfig(BaseConfig):
    """Production configuration — debug mode disabled, stricter settings."""

    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        f'sqlite:///{os.path.join(BASE_DIR, "instance", "career_connect.db")}'
    )


class TestingConfig(BaseConfig):
    """Testing configuration — uses in-memory SQLite database."""

    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False


# --- Config Selector ---
config_by_name = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
}
