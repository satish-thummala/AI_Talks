
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from .env")

client = Groq(api_key=api_key)

MODEL = os.getenv("GROQ_MODEL")


def generate_response(messages):
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.3,
        max_completion_tokens=1024
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    messages = [
        {
            "role": "system",
            "content": "You are a helpful customer support assistant."
        },
        {
            "role": "user",
            "content": "What is your standard delivery time?"
        }
    ]

    answer = generate_response(messages)
    print("AI Response:", answer)
