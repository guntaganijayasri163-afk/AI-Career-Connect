"""
AI Career Connect — Mistral AI Service
=========================================
Handles all interactions with the Mistral API.
Provides methods for chat, prompt engineering, and specialized AI tasks.
"""

import os
from mistralai import Mistral


class MistralService:
    """Client wrapper for the Mistral AI API."""

    # System prompt that defines the AI assistant's persona
    SYSTEM_PROMPT = (
        "You are AI Career Connect, an expert AI career counselor and mentor. "
        "You help users with career guidance, resume improvement, interview preparation, "
        "and career roadmap planning. You are friendly, professional, and encouraging. "
        "Provide actionable, specific advice. Use examples when helpful. "
        "Format responses with clear structure using headings and bullet points when appropriate."
    )

    def __init__(self):
        """Initialize the Mistral client with API key from environment."""
        api_key = os.environ.get('MISTRAL_API_KEY', '')
        if not api_key:
            raise ValueError(
                'MISTRAL_API_KEY is not set. Add it to your .env file.'
            )
        self.client = Mistral(api_key=api_key)
        self.model = os.environ.get('MISTRAL_MODEL', 'mistral-large-latest')

    def chat(self, messages, system_prompt=None):
        """
        Send a chat conversation to Mistral and get a response.

        Args:
            messages (list): List of message dicts with 'role' and 'content' keys.
                            Example: [{'role': 'user', 'content': 'Hello'}]
            system_prompt (str, optional): Custom system prompt. Uses default if None.

        Returns:
            str: The AI assistant's response text.
        """
        system = system_prompt or self.SYSTEM_PROMPT

        # Build full message list with system prompt
        full_messages = [{'role': 'system', 'content': system}]
        full_messages.extend(messages)

        response = self.client.chat.complete(
            model=self.model,
            messages=full_messages,
        )

        return response.choices[0].message.content

    def generate_with_prompt(self, prompt, system_prompt=None):
        """
        Generate a single response from a prompt (no conversation history).

        Args:
            prompt (str): The user prompt.
            system_prompt (str, optional): Custom system prompt.

        Returns:
            str: The AI's response text.
        """
        messages = [{'role': 'user', 'content': prompt}]
        return self.chat(messages, system_prompt=system_prompt)
