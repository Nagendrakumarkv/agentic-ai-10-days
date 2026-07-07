from google import genai

from config import GEMINI_API_KEY

from tools import (
    calculate,
    get_current_time,
    generate_random_number,
)


class GeminiAgent:

    def __init__(self):

        self.client = genai.Client(api_key=GEMINI_API_KEY)

        self.model = "gemini-2.5-flash"

        self.system_prompt = """
You are a Senior Python Mentor.

Rules:
1. Explain simply.
2. Give practical examples.
3. Be beginner friendly.
"""

    def analyze_request(self, user_input):

        user_input = user_input.lower()

        if user_input.startswith("calculate"):

            expression = user_input.replace("calculate", "").strip()

            return calculate(expression)

        elif "time" in user_input:

            return get_current_time()

        elif user_input.startswith("random"):

            parts = user_input.split()

            if len(parts) != 3:
                return "Usage: random 1 100"

            start = int(parts[1])
            end = int(parts[2])

            return generate_random_number(start, end)

        return None

    def ask_gemini(self, user_prompt):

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

    def generate_response(self, user_prompt):

        tool_result = self.analyze_request(user_prompt)

        if tool_result is not None:

            return f"[Tool Result]\n{tool_result}"

        return self.ask_gemini(user_prompt)