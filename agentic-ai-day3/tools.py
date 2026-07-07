from datetime import datetime
import random


def get_current_time():
    """
    Returns the current system date and time.
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def calculate(expression: str):
    """
    Evaluates a simple mathematical expression.
    Example:
        10 + 20
        15 * 8
    """
    try:
        return str(eval(expression))
    except Exception:
        return "Invalid mathematical expression."


def generate_random_number(start: int, end: int):
    """
    Returns a random number between start and end.
    """
    return random.randint(start, end)