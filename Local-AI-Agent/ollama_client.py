
import requests

# Ollama configuration
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen3:4b"
REQUEST_TIMEOUT = 600


def chat_with_llm(prompt):
    """Send a normal prompt to the local LLM."""

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "stream": False,
        "think": False,
        "options": {
            "num_predict": 128
        }
    }

    try:
        print("\nConnecting to Ollama...")

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=REQUEST_TIMEOUT
        )

        response.raise_for_status()
        result = response.json()

        answer = result.get("message", {}).get("content", "")

        if not answer:
            return "Error: Ollama returned an empty response."

        return answer

    except requests.exceptions.ConnectionError:
        return "Error: Cannot connect to Ollama. Check whether Ollama is running."

    except requests.exceptions.Timeout:
        return "Error: Ollama request timed out."

    except requests.exceptions.HTTPError as e:
        return f"HTTP Error from Ollama: {e}"

    except requests.exceptions.RequestException as e:
        return f"Error communicating with Ollama: {e}"

    except (ValueError, KeyError) as e:
        return f"Error processing Ollama response: {e}"



def chat_with_tools(messages, tools):

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "tools": tools,
        "stream": False,
        "think": True,
        "options": {
            "temperature": 0,
            "num_predict": 1024
        }
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=REQUEST_TIMEOUT
        )

        response.raise_for_status()

        data = response.json()
        message = data.get("message", {})

        # Diagnostic information
        print("\n[Ollama Debug]")
        print("Message fields:", list(message.keys()))
        print("Finish reason:", data.get("done_reason"))
        print("Thinking:", message.get("thinking", "")[:1000])
        print("Content:", message.get("content", ""))
        print("Tool calls:", message.get("tool_calls", []))

        return message

    except requests.exceptions.Timeout:
        raise RuntimeError("Ollama request timed out.")

    except requests.exceptions.ConnectionError:
        raise RuntimeError(
            "Cannot connect to Ollama. Make sure Ollama is running."
        )

    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Ollama API error: {e}")

    except (KeyError, ValueError) as e:
        raise RuntimeError(f"Invalid Ollama response: {e}")



if __name__ == "__main__":

    question = "Explain what an AI Agent is in simple terms."

    print("\nUser:", question)

    answer = chat_with_llm(question)

    print("\nLocal LLM Response:")
    print(answer)
