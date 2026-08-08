"""
AI Career Connect — Dashboard Routes
=======================================
Dynamic dashboard with user stats, activity, and analytics.
Blueprint prefix: /dashboard
"""

from flask import Blueprint, render_template, jsonify
from flask_login import login_required, current_user
from app.models.conversation import Conversation, Message
from app.models.resume import Resume

dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/')
@login_required
def index():
    """Render the main dashboard page."""
    return render_template('dashboard/dashboard.html')


@dashboard_bp.route('/stats')
@login_required
def get_stats():
    """Get dashboard statistics for the current user."""

    # --- Conversation Stats ---
    total_conversations = Conversation.query.filter_by(user_id=current_user.id).count()
    total_messages = (
        Message.query
        .join(Conversation)
        .filter(Conversation.user_id == current_user.id)
        .count()
    )

    # --- Feature Usage Breakdown ---
    chat_count = Conversation.query.filter_by(
        user_id=current_user.id, feature='chat'
    ).count()
    interview_count = Conversation.query.filter_by(
        user_id=current_user.id, feature='interview'
    ).count()
    roadmap_count = Conversation.query.filter_by(
        user_id=current_user.id, feature='roadmap'
    ).count()
    resume_count = Resume.query.filter_by(user_id=current_user.id).count()

    # --- Recent Activity ---
    recent_conversations = (
        Conversation.query
        .filter_by(user_id=current_user.id)
        .order_by(Conversation.updated_at.desc())
        .limit(5)
        .all()
    )
    recent_activity = [
        {
            'id': conv.id,
            'title': conv.title,
            'feature': conv.feature,
            'updated_at': conv.updated_at.isoformat() if conv.updated_at else None,
        }
        for conv in recent_conversations
    ]

    # --- Resume Scores ---
    resumes = Resume.query.filter_by(user_id=current_user.id).all()
    resume_scores = [
        {
            'filename': r.original_filename,
            'score': r.score,
            'created_at': r.created_at.isoformat() if r.created_at else None,
        }
        for r in resumes if r.score is not None
    ]

    return jsonify({
        'success': True,
        'stats': {
            'total_conversations': total_conversations,
            'total_messages': total_messages,
            'feature_usage': {
                'chat': chat_count,
                'interview': interview_count,
                'roadmap': roadmap_count,
                'resume': resume_count,
            },
            'recent_activity': recent_activity,
            'resume_scores': resume_scores,
        },
    })
