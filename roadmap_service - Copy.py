"""
AI Career Connect — Roadmap Service
======================================
Generates personalized career roadmaps using Mistral AI.
"""

from app.services.mistral_service import MistralService


class RoadmapService:
    """Generates structured career roadmaps with milestones and timelines."""

    ROADMAP_PROMPT = """Create a detailed, personalized career roadmap with the following details:

- **Current Role**: {current_role}
- **Target Role**: {target_role}
- **Current Skills**: {skills}
- **Years of Experience**: {experience_years}
- **Desired Timeline**: {timeline}

Please provide:

1. **Overview**: Brief summary of the career transition path.
2. **Phase-by-Phase Roadmap**: Break the journey into 3-5 phases, each with:
   - Phase name and timeline (e.g., "Month 1-3")
   - Key objectives
   - Skills to learn
   - Recommended resources (courses, certifications, books)
   - Milestones to achieve
3. **Skills Gap Analysis**: What skills are missing vs. what's already covered.
4. **Recommended Certifications**: Industry-recognized certifications for the target role.
5. **Portfolio Projects**: 2-3 project ideas to demonstrate skills.
6. **Networking Tips**: How to connect with professionals in the target field.
7. **Expected Salary Range**: For the target role (approximate).

Format the roadmap with clear headers, bullet points, and emojis for visual appeal.
"""

    def generate_roadmap(self, current_role='', target_role='', skills='',
                         experience_years=0, timeline='12 months'):
        """
        Generate a personalized career roadmap.

        Args:
            current_role (str): User's current job role.
            target_role (str): Desired target role.
            skills (str): Comma-separated current skills.
            experience_years (int): Years of professional experience.
            timeline (str): Desired transition timeline.

        Returns:
            str: Formatted career roadmap.
        """
        if not current_role:
            current_role = 'Not specified (career starter)'
        if not skills:
            skills = 'Not specified'

        prompt = self.ROADMAP_PROMPT.format(
            current_role=current_role,
            target_role=target_role,
            skills=skills,
            experience_years=experience_years,
            timeline=timeline,
        )

        system_prompt = (
            "You are a senior career counselor with 20+ years of experience in career transitions. "
            "Create detailed, realistic, and actionable career roadmaps. "
            "Be specific with resource recommendations — name actual courses, certifications, "
            "and platforms. Tailor advice to the user's current level."
        )

        mistral = MistralService()
        return mistral.generate_with_prompt(prompt, system_prompt=system_prompt)
