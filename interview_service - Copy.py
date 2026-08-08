"""
AI Career Connect — Interview Service
========================================
Generates role-specific interview questions using Mistral AI.
"""

from app.services.mistral_service import MistralService


class InterviewService:
    """Generates interview questions tailored to role, level, and domain."""

    QUESTION_PROMPT = """Generate exactly {num_questions} interview questions for the following role:

- **Job Role**: {job_role}
- **Experience Level**: {experience_level}
- **Domain/Industry**: {domain}

Requirements:
1. Mix of technical and behavioral questions appropriate for the level.
2. Include at least 2 situational/scenario-based questions.
3. For each question, provide a brief hint about what the interviewer is looking for.
4. Order questions from warm-up to challenging.

Format each question as:
**Q1:** [Question text]
💡 **What they're looking for:** [Brief explanation]

Generate all {num_questions} questions now.
"""

    def generate_questions(self, job_role, experience_level='mid', domain='', num_questions=10):
        """
        Generate interview questions for a specific role.

        Args:
            job_role (str): The target job role (e.g., "Python Developer").
            experience_level (str): 'junior', 'mid', or 'senior'.
            domain (str): Industry/domain (e.g., "FinTech", "Healthcare").
            num_questions (int): Number of questions to generate.

        Returns:
            str: Formatted interview questions with hints.
        """
        if not domain:
            domain = 'General / Technology'

        prompt = self.QUESTION_PROMPT.format(
            job_role=job_role,
            experience_level=experience_level,
            domain=domain,
            num_questions=num_questions,
        )

        system_prompt = (
            "You are an experienced technical interviewer and HR professional. "
            "Generate realistic, practical interview questions that companies actually ask. "
            "Tailor the difficulty to the experience level specified."
        )

        mistral = MistralService()
        return mistral.generate_with_prompt(prompt, system_prompt=system_prompt)
