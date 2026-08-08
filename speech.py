"""
AI Career Connect — Speech Routes
====================================
Handles Speech-to-Text and Text-to-Speech conversions.
Blueprint prefix: /speech
"""

import os
import uuid
from flask import Blueprint, request, jsonify, send_file, current_app
from flask_login import login_required
from app.services.speech_service import SpeechService

speech_bp = Blueprint('speech', __name__)


@speech_bp.route('/to-text', methods=['POST'])
@login_required
def speech_to_text():
    """
    Convert uploaded audio file to text.
    Accepts: audio file via multipart form data.
    Returns: JSON with transcribed text.
    """
    if 'audio' not in request.files:
        return jsonify({'error': 'No audio file provided'}), 400

    audio_file = request.files['audio']
    if audio_file.filename == '':
        return jsonify({'error': 'No file selected'}), 400

    # Save audio temporarily
    temp_dir = os.path.join(current_app.static_folder, 'uploads', 'temp')
    os.makedirs(temp_dir, exist_ok=True)

    temp_filename = f'{uuid.uuid4().hex}.wav'
    temp_path = os.path.join(temp_dir, temp_filename)

    try:
        audio_file.save(temp_path)

        speech_service = SpeechService()
        text = speech_service.speech_to_text(temp_path)

        return jsonify({
            'success': True,
            'text': text,
        })
    except Exception as e:
        return jsonify({'error': f'Transcription failed: {str(e)}'}), 500
    finally:
        # Clean up temp file
        if os.path.exists(temp_path):
            os.remove(temp_path)


@speech_bp.route('/to-speech', methods=['POST'])
@login_required
def text_to_speech():
    """
    Convert text to speech audio file.
    Accepts: JSON with 'text' field.
    Returns: Audio file (MP3).
    """
    data = request.get_json()
    text = data.get('text', '').strip()

    if not text:
        return jsonify({'error': 'No text provided'}), 400

    # Generate audio
    temp_dir = os.path.join(current_app.static_folder, 'uploads', 'temp')
    os.makedirs(temp_dir, exist_ok=True)

    output_filename = f'{uuid.uuid4().hex}.mp3'
    output_path = os.path.join(temp_dir, output_filename)

    try:
        speech_service = SpeechService()
        speech_service.text_to_speech(text, output_path)

        return send_file(
            output_path,
            mimetype='audio/mpeg',
            as_attachment=False,
            download_name='response.mp3',
        )
    except Exception as e:
        return jsonify({'error': f'Speech synthesis failed: {str(e)}'}), 500
