
import json

from groq_client import client, MODEL
from knowledge_retrieval import retrieve_information

from support_tools import (
    get_order_details,
    cancel_order,
    create_return_request
)


SYSTEM_PROMPT = """
You are a helpful customer support assistant for TechStore.

Your responsibilities:
1. Answer questions politely and professionally.
2. Use company knowledge to answer policy questions.
3. Use available tools for customer order operations.
4. Never invent order details or company policies.
5. Always use the actual tool results when answering.
6. If an order is not found, explain that clearly.
7. Never claim an action succeeded unless the tool
   confirms success.
8. Escalate unresolved or exceptional issues to
   human support.

For cancellations and returns, execute the corresponding
tool only when the customer explicitly requests the action.
"""


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_order_details",
            "description": "Retrieve customer order details using an order ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "The customer order ID."
                    }
                },
                "required": ["order_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "cancel_order",
            "description": "Cancel an order that is still being processed.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "The customer order ID."
                    }
                },
                "required": ["order_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_return_request",
            "description": "Submit a return request for a delivered order.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "The customer order ID."
                    }
                },
                "required": ["order_id"]
            }
        }
    }
]


def execute_tool(tool_name, arguments):

    available_tools = {
        "get_order_details": get_order_details,
        "cancel_order": cancel_order,
        "create_return_request": create_return_request
    }

    tool_function = available_tools.get(tool_name)

    if not tool_function:
        return {"success": False, "message": "Unknown tool."}

    return tool_function(**arguments)


def customer_support_agent(question):

    context = retrieve_information(question)

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": f"""
Company Knowledge:
{context if context else "No relevant policy information found."}

Customer Question:
{question}
"""
        }
    ]

    # Allow the model to request tools
    for _ in range(5):

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
            temperature=0.3,
            max_completion_tokens=1024
        )

        message = response.choices[0].message

        # No more tool calls: return the final answer
        if not message.tool_calls:
            return message.content or "I couldn't generate a response."

        # Add the assistant's tool request to conversation
        messages.append({
            "role": "assistant",
            "content": message.content,
            "tool_calls": [
                tool.model_dump(exclude_none=True)
                for tool in message.tool_calls
            ]
        })

        # Execute each requested tool
        for tool_call in message.tool_calls:

            tool_name = tool_call.function.name

            arguments = json.loads(
                tool_call.function.arguments
            )

            print(f"\n[Tool Called] {tool_name}")
            print(f"[Arguments] {arguments}")

            result = execute_tool(tool_name, arguments)

            print(f"[Tool Result] {result}")

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result)
            })

    return (
        "I couldn't complete this request. "
        "Please contact human support."
    )


if __name__ == "__main__":

    print("TechStore AI Customer Support")
    print("--------------------------------")

    question = input("\nCustomer: ")

    response = customer_support_agent(question)

    print("\nAI Support Agent:", response)
