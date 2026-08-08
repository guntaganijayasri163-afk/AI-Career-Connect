"""
AI Career Connect — Resume Model
==================================
Stores uploaded resume metadata and AI analysis results.
"""

from datetime import datetime, timezone
from app.extensions import db


class Resume(db.Model):
    """Stores resume file info and AI-generated analysis."""

    __tablename__ = 'resumes'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    filename = db.Column(db.String(255), nullable=False)
    original_filename = db.Column(db.String(255), nullable=False)
    file_path = db.Column(db.String(500), nullable=False)
    file_size = db.Column(db.Integer, nullable=True)  # in bytes
    extracted_text = db.Column(db.Text, nullable=True)
    ai_analysis = db.Column(db.Text, nullable=True)  # JSON string of AI suggestions
    score = db.Column(db.Integer, nullable=True)  # Resume score out of 100
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        return f'<Resume {self.id}: {self.original_filename}>'
