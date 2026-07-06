from actions import greet
from actions import get_time
from actions import add_numbers


class SimpleAgent:

    def process(self, user_input):

        user_input = user_input.lower()

        if "hello" in user_input or "hi" in user_input:
            return greet()

        elif "time" in user_input:
            return get_time()

        elif "add" in user_input:

            numbers = user_input.split()

            try:
                num1 = int(numbers[1])
                num2 = int(numbers[2])

                return f"Answer = {add_numbers(num1, num2)}"

            except:
                return "Please enter numbers like: add 10 20"

        else:
            return "Sorry, I don't understand that command."