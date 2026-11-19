
import requests

URL = "http://localhost:11434/api/chat"

tools = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Calculate a mathematical expression.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string"
                    }
                },
                "required": ["expression"]
            }
        }
    }
]

payload = {
    "model": "qwen3:4b",
    "messages": [
        {
            "role": "user",
            "content": "Use the calculator tool to calculate 250 * 4. You must call the tool."
        }
    ],
    "tools": tools,
    "stream": False,
    "think": True,
    "options": {
        "temperature": 0,
        "num_predict": 256
    }
}

response = requests.post(URL, json=payload, timeout=600)
response.raise_for_status()

message = response.json()["message"]

print("\nModel response:")
print(message.get("content", ""))

print("\nTool calls:")
print(message.get("tool_calls", []))
