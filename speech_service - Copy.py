"""
AI Career Connect — Speech Service
=====================================
Server-side Speech-to-Text and Text-to-Speech processing.
Uses SpeechRecognition for STT and gTTS for TTS.
"""

import speech_recognition as sr
from gtts import gTTS


class SpeechService:
    """Handles speech-to-text and text-to-speech conversions on the server."""

    def __init__(self):
        """Initialize the speech recognizer."""
        self.recognizer = sr.Recognizer()

    def speech_to_text(self, audio_file_path):
        """
        Convert an audio file to text using Google Speech Recognition.

        Args:
            audio_file_path (str): Path to the audio file (WAV format preferred).

        Returns:
            str: The transcribed text.

        Raises:
            Exception: If transcription fails.
        """
        with sr.AudioFile(audio_file_path) as source:
            # Adjust for ambient noise
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio_data = self.recognizer.record(source)

        try:
            # Use Google's free speech recognition
            text = self.recognizer.recognize_google(audio_data)
            return text
        except sr.UnknownValueError:
            raise Exception('Could not understand the audio. Please try again.')
        except sr.RequestError as e:
            raise Exception(f'Speech recognition service error: {str(e)}')

    def text_to_speech(self, text, output_path, lang='en'):
        """
        Convert text to an MP3 audio file using Google Text-to-Speech.

        Args:
            text (str): The text to convert to speech.
            output_path (str): Path to save the output MP3 file.
            lang (str): Language code (default: 'en' for English).
        """
        tts = gTTS(text=text, lang=lang, slow=False)
        tts.save(output_path)
