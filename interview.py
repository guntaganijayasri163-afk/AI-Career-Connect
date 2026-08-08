"""
AI Career Connect — Interview Routes
=======================================
Generate role-specific interview questions using AI.
Blueprint prefix: /interview
"""

from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
from app.extensions import db
from app.models.conversation import Conversation, Message
from app.services.interview_service import InterviewService

interview_bp = Blueprint('interview', __name__)


@interview_bp.route('/')
@login_required
def index():
    """Render the interview question generator page."""
    return render_template('interview/interview.html')


@interview_bp.route('/generate', methods=['POST'])
@login_required
def generate():
    """Generate interview questions based on role and experience."""
    data = request.get_json()
    job_role = data.get('job_role', '').strip()
    experience_level = data.get('experience_level', 'mid')  # junior, mid, senior
    domain = data.get('domain', '').strip()
    num_questions = data.get('num_questions', 10)

    if not job_role:
        return jsonify({'error': 'Job role is required'}), 400

    try:
        interview_service = InterviewService()
        questions = interview_service.generate_questions(
            job_role=job_role,
            experience_level=experience_level,
            domain=domain,
            num_questions=num_questions,
        )

        # Save to conversation history
        conversation = Conversation(
            user_id=current_user.id,
            title=f'Interview Prep: {job_role}',
            feature='interview',
        )
        db.session.add(conversation)
        db.session.commit()

        # Save the request
        user_msg = Message(
            conversation_id=conversation.id,
            role='user',
            content=f'Generate {num_questions} interview questions for {job_role} ({experience_level} level)',
        )
        db.session.add(user_msg)

        # Save the response
        ai_msg = Message(
            conversation_id=conversation.id,
            role='assistant',
            content=questions,
        )
        db.session.add(ai_msg)
        db.session.commit()

        return jsonify({
            'success': True,
            'questions': questions,
            'conversation_id': conversation.id,
        })
    except Exception as e:
        return jsonify({'error': f'Generation failed: {str(e)}'}), 500
