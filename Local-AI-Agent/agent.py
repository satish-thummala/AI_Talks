
from ollama_client import chat_with_tools

from tools import (
    calculator,
    read_csv_file,
    search_files,
    generate_report
)

from memory import (
    remember_information,
    recall_information
)


# Tools available to the local LLM
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "remember_information",
            "description": "Save important information from the user's conversation into persistent memory. Use this when the user explicitly asks you to remember something.",
            "parameters": {
                "type": "object",
                "properties": {
                    "key": {
                        "type": "string",
                        "description": "A short descriptive name for the information."
                    },
                    "value": {
                        "type": "string",
                        "description": "The information that should be remembered."
                    }
                },
                "required": ["key", "value"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "recall_information",
            "description": "Search persistent memory for information from previous interactions. Use this when the user asks about something previously remembered.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "A keyword or phrase to search for in memory."
                    }
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Perform mathematical calculations using a mathematical expression.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "Mathematical expression to calculate."
                    }
                },
                "required": ["expression"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "read_csv_file",
            "description": "Read an actual CSV file and return its row count, columns, sample records, and total revenue when available.",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "Relative path of the CSV file."
                    }
                },
                "required": ["file_path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_files",
            "description": "Search project files using a filename keyword.",
            "parameters": {
                "type": "object",
                "properties": {
                    "keyword": {
                        "type": "string",
                        "description": "Keyword to search for."
                    }
                },
                "required": ["keyword"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "generate_report",
            "description": "Save the supplied report content as a text file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "content": {
                        "type": "string",
                        "description": "Complete report content to save."
                    }
                },
                "required": ["content"]
            }
        }
    }
]


# Connect tool names to real Python functions
AVAILABLE_FUNCTIONS = {
    "calculator": calculator,
    "read_csv_file": read_csv_file,
    "search_files": search_files,
    "generate_report": generate_report,
    "remember_information": remember_information,
    "recall_information": recall_information
}


EXPECTED_ARGUMENTS = {
    "calculator": {"expression"},
    "read_csv_file": {"file_path"},
    "search_files": {"keyword"},
    "generate_report": {"content"},
    "remember_information": {"key", "value"},
    "recall_information": {"query"}
}


class LocalAIAgent:

    def __init__(self):

        
        self.system_prompt = """
You are a tool-using AI assistant running locally with Qwen3.

You have six available Python tools:

1. calculator
2. read_csv_file
3. search_files
4. generate_report
5. remember_information
6. recall_information

TOOL USAGE RULES:

1. When asked to analyze a CSV file, call read_csv_file.

2. When asked to perform a mathematical calculation,
   call calculator when needed.

3. When asked to search for files, call search_files.

4. When asked to create or save a report,
   call generate_report.

5. When the user explicitly asks you to remember
   information, call remember_information.

6. When the user asks about previously remembered
   information, call recall_information.

7. Always use the actual results returned by Python tools.

8. Never invent file contents, calculations,
   memory records, or tool execution results.

9. Never merely describe a tool call in ordinary text.
   Request the actual function call.

10. You may call multiple tools in separate rounds
    to complete a task.

11. After completing the requested task, provide
    a clear and concise final response.

12. Never claim that information was saved unless
    the memory tool confirms successful storage.

13. Never claim that information was retrieved
    unless the recall tool returns it.
"""

    def run(self, user_input):

        messages = [
            {
                "role": "system",
                "content": self.system_prompt
            },
            {
                "role": "user",
                "content": user_input
            }
        ]

        max_steps = 8

        for step in range(max_steps):

            print(f"\n[Agent] Decision round {step + 1}...")
            print("[Agent] Sending request to local LLM...")

            response = chat_with_tools(messages, TOOLS)

            # Display what the model actually returned
            print("\n[Agent] Model response received.")

            tool_calls = response.get("tool_calls", [])

            print("[Agent] Tool calls received:", len(tool_calls))

            # Preserve the complete assistant response
            messages.append(response)

            # If no tool was requested, return the final answer
            if not tool_calls:

                final_answer = response.get("content", "")

                if final_answer:
                    print("\n[Agent] Final response received.")
                    return final_answer

                return (
                    "The model returned neither a tool call "
                    "nor a final response."
                )

            # Execute each requested tool
            for tool_call in tool_calls:

                function_details = tool_call.get("function", {})

                function_name = function_details.get("name")
                arguments = function_details.get("arguments", {})

                print(f"\n[Agent] Selected tool: {function_name}")
                print(f"[Agent] Arguments: {arguments}")

                if function_name not in AVAILABLE_FUNCTIONS:

                    result = "Error: Tool is not available."

                elif not isinstance(arguments, dict):

                    result = "Error: Invalid tool arguments."

                elif set(arguments.keys()) != EXPECTED_ARGUMENTS[function_name]:

                    result = "Error: Unexpected or missing arguments."

                else:

                    try:
                        function = AVAILABLE_FUNCTIONS[function_name]

                        print("[Agent] Executing Python function...")

                        result = function(**arguments)

                    except Exception as e:

                        result = f"Tool execution error: {e}"

                print("\n[Tool Result]")
                print(result)

                # Return the actual execution result to the LLM
                messages.append({
                    "role": "tool",
                    "tool_name": function_name,
                    "content": str(result)
                })

        return "The agent reached its maximum tool-calling steps."


if __name__ == "__main__":

    agent = LocalAIAgent()

    task = """
Remember the following business preferences:

1. Our preferred currency is USD.
2. Our target market is small businesses in the United States.
3. Our business reports should be concise and professional.

Save these preferences in your persistent memory.
"""

    print("\n========== LOCAL AI AGENT ==========")

    result = agent.run(task)

    print("\n========== FINAL AGENT RESPONSE ==========")
    print(result)
    print("==========================================")
