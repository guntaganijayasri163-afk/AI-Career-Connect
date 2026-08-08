"""
AI Career Connect — Resume Service
=====================================
Handles resume file parsing and AI-powered analysis.
Supports PDF, DOCX, DOC, and TXT formats.
"""

import os
import json
from PyPDF2 import PdfReader
from docx import Document
from app.services.mistral_service import MistralService


class ResumeService:
    """Parses resumes and sends them to Mistral AI for analysis."""

    ANALYSIS_PROMPT = """You are an expert resume reviewer and career coach. 
Analyze the following resume and provide:

1. **Overall Score** (0-100): Rate the resume quality.
2. **Strengths**: What the resume does well (3-5 points).
3. **Weaknesses**: Areas that need improvement (3-5 points).
4. **Suggestions**: Specific, actionable improvements.
5. **Missing Sections**: Any important sections that are missing.
6. **ATS Compatibility**: How well it would pass Applicant Tracking Systems.
7. **Keywords**: Recommended keywords to add based on the content.

Format your response in clear sections with bullet points.

Resume Content:
{resume_text}
"""

    def extract_text(self, file_path):
        """
        Extract text content from a resume file.

        Args:
            file_path (str): Path to the resume file.

        Returns:
            str: Extracted text content.

        Raises:
            ValueError: If the file format is not supported.
        """
        ext = os.path.splitext(file_path)[1].lower()

        if ext == '.pdf':
            return self._extract_from_pdf(file_path)
        elif ext in ('.docx', '.doc'):
            return self._extract_from_docx(file_path)
        elif ext == '.txt':
            return self._extract_from_txt(file_path)
        else:
            raise ValueError(f'Unsupported file format: {ext}')

    def _extract_from_pdf(self, file_path):
        """Extract text from a PDF file."""
        reader = PdfReader(file_path)
        text_parts = []
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text_parts.append(page_text)
        return '\n'.join(text_parts)

    def _extract_from_docx(self, file_path):
        """Extract text from a DOCX file."""
        doc = Document(file_path)
        return '\n'.join(paragraph.text for paragraph in doc.paragraphs if paragraph.text)

    def _extract_from_txt(self, file_path):
        """Extract text from a plain text file."""
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()

    def analyze_resume(self, resume_text):
        """
        Analyze resume text using Mistral AI.

        Args:
            resume_text (str): The extracted resume text.

        Returns:
            dict: Analysis results with 'analysis' (str) and 'score' (int) keys.
        """
        if not resume_text or len(resume_text.strip()) < 50:
            return {
                'analysis': 'The resume appears to be empty or too short to analyze.',
                'score': 0,
            }

        prompt = self.ANALYSIS_PROMPT.format(resume_text=resume_text)

        mistral = MistralService()
        system_prompt = (
            "You are an expert ATS resume reviewer. Provide detailed, "
            "actionable feedback. Always include a numerical score out of 100."
        )
        analysis = mistral.generate_with_prompt(prompt, system_prompt=system_prompt)

        # Try to extract score from the response
        score = self._extract_score(analysis)

        return {
            'analysis': analysis,
            'score': score,
        }

    def _extract_score(self, analysis_text):
        """
        Attempt to extract a numerical score from the AI's analysis text.

        Args:
            analysis_text (str): The AI's analysis response.

        Returns:
            int: Extracted score (0-100), or 50 as default.
        """
        import re
        # Look for patterns like "Score: 75", "75/100", "Overall Score: 80"
        patterns = [
            r'(?:score|rating)[:\s]*(\d{1,3})\s*(?:/\s*100)?',
            r'(\d{1,3})\s*/\s*100',
            r'(\d{1,3})\s*out\s*of\s*100',
        ]
        for pattern in patterns:
            match = re.search(pattern, analysis_text, re.IGNORECASE)
            if match:
                score = int(match.group(1))
                return min(max(score, 0), 100)  # Clamp to 0-100

        return 50  # Default score if none found
