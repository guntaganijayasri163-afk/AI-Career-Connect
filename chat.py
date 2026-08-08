"""
AI Career Connect — Chat Routes
=================================
AI chat assistant powered by Mistral API.
Blueprint prefix: /chat
"""

from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
from app.extensions import db
from app.models.conversation import Conversation, Message
from app.services.mistral_service import MistralService

chat_bp = Blueprint('chat', __name__)


@chat_bp.route('/')
@login_required
def index():
    """Render the chat interface with conversation history."""
    conversations = (
        Conversation.query
        .filter_by(user_id=current_user.id, feature='chat')
        .order_by(Conversation.updated_at.desc())
        .all()
    )
    return render_template('chat/chat.html', conversations=conversations)


@chat_bp.route('/new', methods=['POST'])
@login_required
def new_conversation():
    """Create a new chat conversation."""
    conversation = Conversation(
        user_id=current_user.id,
        title='New Chat',
        feature='chat',
    )
    db.session.add(conversation)
    db.session.commit()

    return jsonify({
        'success': True,
        'conversation_id': conversation.id,
    })


@chat_bp.route('/send', methods=['POST'])
@login_required
def send_message():
    """Send a message to the AI and get a response."""
    data = request.get_json()
    user_message = data.get('message', '').strip()
    conversation_id = data.get('conversation_id')

    if not user_message:
        return jsonify({'error': 'Message cannot be empty'}), 400

    # --- Get or create conversation ---
    if conversation_id:
        conversation = Conversation.query.filter_by(
            id=conversation_id, user_id=current_user.id
        ).first()
    else:
        conversation = None

    if not conversation:
        conversation = Conversation(
            user_id=current_user.id,
            title=user_message[:50] + ('...' if len(user_message) > 50 else ''),
            feature='chat',
        )
        db.session.add(conversation)
        db.session.commit()

    # --- Save user message ---
    user_msg = Message(
        conversation_id=conversation.id,
        role='user',
        content=user_message,
    )
    db.session.add(user_msg)
    db.session.commit()

    # --- Build message history for context ---
    history = [
        {'role': msg.role, 'content': msg.content}
        for msg in conversation.messages.order_by(Message.created_at.asc()).all()
    ]

    # --- Get AI response ---
    try:
        mistral = MistralService()
        ai_response = mistral.chat(history)
    except Exception as e:
        ai_response = f"I'm sorry, I encountered an error: {str(e)}"

    # --- Save AI response ---
    ai_msg = Message(
        conversation_id=conversation.id,
        role='assistant',
        content=ai_response,
    )
    db.session.add(ai_msg)
    db.session.commit()

    return jsonify({
        'success': True,
        'conversation_id': conversation.id,
        'response': ai_response,
    })


@chat_bp.route('/history/<int:conversation_id>')
@login_required
def get_history(conversation_id):
    """Get all messages for a specific conversation."""
    conversation = Conversation.query.filter_by(
        id=conversation_id, user_id=current_user.id
    ).first_or_404()

    messages = [
        msg.to_dict()
        for msg in conversation.messages.order_by(Message.created_at.asc()).all()
    ]

    return jsonify({
        'success': True,
        'conversation_id': conversation.id,
        'title': conversation.title,
        'messages': messages,
    })


@chat_bp.route('/delete/<int:conversation_id>', methods=['DELETE'])
@login_required
def delete_conversation(conversation_id):
    """Delete a conversation and all its messages."""
    conversation = Conversation.query.filter_by(
        id=conversation_id, user_id=current_user.id
    ).first_or_404()

    Message.query.filter_by(conversation_id=conversation.id).delete()
    db.session.delete(conversation)
    db.session.commit()

    return jsonify({'success': True})
