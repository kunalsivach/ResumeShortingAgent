import os

from dotenv import load_dotenv
from openai import OpenAI


def main():
    load_dotenv()

    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit(
            "OPENAI_API_KEY is missing. Add your API key to the .env file first."
        )

    client = OpenAI()
    model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    conversation = []

    print("Agent ready. Type 'exit' or 'quit' to stop.")

    while True:
        try:
            message = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break

        if message.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break
        if not message:
            continue

        conversation.append({"role": "user", "content": message})
        response = client.responses.create(
            model=model,
            input=conversation,
        )
        answer = response.output_text
        print(f"\nAgent: {answer}")
        conversation.append({"role": "assistant", "content": answer})


if __name__ == "__main__":
    main()
