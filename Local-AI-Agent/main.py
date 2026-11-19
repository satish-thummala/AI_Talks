
from agent import LocalAIAgent


def main():

    print("\n========================================")
    print("       LOCAL AI AGENT - DEMO")
    print("========================================")

    print("\nInitializing Local AI Agent...")

    agent = LocalAIAgent()

    print("\nAgent is ready!")
    print("\nYou can ask the agent to:")
    print("- Perform calculations")
    print("- Analyze sales data")
    print("- Search project files")
    print("- Generate business reports")
    print("- Recall saved information")

    print("\nType 'exit' to stop the agent.")

    while True:

        user_input = input("\nYou: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("\nAgent session ended.")
            break

        if not user_input:
            continue

        print("\n========== AGENT EXECUTION ==========")

        result = agent.run(user_input)

        print("\n========== FINAL RESPONSE ==========")
        print(result)
        print("=====================================")


if __name__ == "__main__":
    main()
