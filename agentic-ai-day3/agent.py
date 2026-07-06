from google import genai

from config import GEMINI_API_KEY


class GeminiAgent:

    def __init__(self):

        self.client = genai.Client(api_key=GEMINI_API_KEY)

        self.model = "gemini-2.5-flash"

        self.system_prompt = """
You are a Senior Python Mentor.

Rules:

1. Explain step by step.
2. Use beginner-friendly language.
3. Give practical examples.
4. Never skip important concepts.
"""

    def generate_response(self, user_prompt):

        final_prompt = f"""
{self.system_prompt}

User:
{user_prompt}
"""

        response = self.client.models.generate_content(
            model=self.model,
            contents=final_prompt,
        )

        return response.text