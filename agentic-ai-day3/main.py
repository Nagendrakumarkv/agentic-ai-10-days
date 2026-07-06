from agent import GeminiAgent


def main():

    print("=" * 60)
    print("      Agentic AI - Day 3")
    print("      Gemini AI Chat")
    print("=" * 60)

    print("\nType 'exit' to quit.\n")

    agent = GeminiAgent()

    while True:

        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("\nGoodbye!")
            break

        try:

            response = agent.generate_response(user_input)

            print("\nGemini:")
            print(response)

        except Exception as e:

            print("\nAn error occurred:")
            print(e)


if __name__ == "__main__":
    main()