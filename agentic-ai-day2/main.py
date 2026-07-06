from agent import PromptAgent


def main():

    agent = PromptAgent()

    print("=" * 50)
    print(" Prompt Engineering Demo")
    print(" Type 'exit' to quit")
    print("=" * 50)

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            print("\nGoodbye!")
            break

        response = agent.generate_response(user_input)

        print("\nAssistant:")
        print(response)


if __name__ == "__main__":
    main()