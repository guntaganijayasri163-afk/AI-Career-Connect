"""
AI Career Connect — Roadmap Routes
=====================================
Generate personalized career roadmaps using AI.
Blueprint prefix: /roadmap
"""

from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
from app.extensions import db
from app.models.conversation import Conversation, Message
from app.services.roadmap_service import RoadmapService

roadmap_bp = Blueprint('roadmap', __name__)


@roadmap_bp.route('/')
@login_required
def index():
    """Render the career roadmap generator page."""
    return render_template('roadmap/roadmap.html')


@roadmap_bp.route('/generate', methods=['POST'])
@login_required
def generate():
    """Generate a personalized career roadmap."""
    data = request.get_json()
    current_role = data.get('current_role', '').strip()
    target_role = data.get('target_role', '').strip()
    skills = data.get('skills', '').strip()
    experience_years = data.get('experience_years', 0)
    timeline = data.get('timeline', '12 months')

    if not target_role:
        return jsonify({'error': 'Target role is required'}), 400

    try:
        roadmap_service = RoadmapService()
        roadmap = roadmap_service.generate_roadmap(
            current_role=current_role,
            target_role=target_role,
            skills=skills,
            experience_years=experience_years,
            timeline=timeline,
        )

        # Save to conversation history
        conversation = Conversation(
            user_id=current_user.id,
            title=f'Roadmap: {current_role} → {target_role}',
            feature='roadmap',
        )
        db.session.add(conversation)
        db.session.commit()

        user_msg = Message(
            conversation_id=conversation.id,
            role='user',
            content=f'Generate career roadmap from {current_role} to {target_role} in {timeline}',
        )
        db.session.add(user_msg)

        ai_msg = Message(
            conversation_id=conversation.id,
            role='assistant',
            content=roadmap,
        )
        db.session.add(ai_msg)
        db.session.commit()

        return jsonify({
            'success': True,
            'roadmap': roadmap,
            'conversation_id': conversation.id,
        })
    except Exception as e:
        return jsonify({'error': f'Generation failed: {str(e)}'}), 500
