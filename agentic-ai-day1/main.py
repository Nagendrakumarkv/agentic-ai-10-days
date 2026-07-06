from agent import SimpleAgent

agent = SimpleAgent()

print("====================================")
print(" Welcome to My First AI Agent ")
print(" Type 'exit' to quit")
print("====================================")

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Agent: Goodbye!")
        break

    response = agent.process(user_input)

    print(f"Agent: {response}")