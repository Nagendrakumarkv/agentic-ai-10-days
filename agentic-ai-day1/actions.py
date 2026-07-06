from datetime import datetime


def greet():
    return "Hello! I am your first AI Agent."


def get_time():
    current_time = datetime.now()
    return f"Current time is: {current_time.strftime('%H:%M:%S')}"


def add_numbers(a, b):
    return a + b