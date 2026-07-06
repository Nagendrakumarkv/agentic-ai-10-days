from prompts import SYSTEM_PROMPT


class PromptAgent:

    def __init__(self):
        self.system_prompt = SYSTEM_PROMPT
        self.history = []

    def build_prompt(self, user_prompt):

        conversation = ""

        for message in self.history:
            conversation += message + "\n"

        final_prompt = f"""
{self.system_prompt}

Conversation History:
{conversation}

Current User:
{user_prompt}
"""

        return final_prompt

    def generate_response(self, user_prompt):

        final_prompt = self.build_prompt(user_prompt)

        print("\n==============================")
        print("PROMPT SENT TO LLM")
        print("==============================")
        print(final_prompt)

        response = (
            "Simulated LLM Response"
        )

        self.history.append(f"User: {user_prompt}")
        self.history.append(f"Assistant: {response}")

        return response