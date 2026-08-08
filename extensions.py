"""
AI Career Connect — Flask Extensions
======================================
Singleton instances of Flask extensions.
Created here to avoid circular imports between modules.

Usage:
    from app.extensions import db, login_manager, bcrypt
"""

from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

# --- Database ORM ---
db = SQLAlchemy()

# --- Authentication ---
login_manager = LoginManager()

# --- Password Hashing ---
bcrypt = Bcrypt()
