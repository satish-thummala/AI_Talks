
import json
from pathlib import Path
from datetime import datetime

# Store memory in the project directory
BASE_DIR = Path(__file__).resolve().parent
MEMORY_FILE = BASE_DIR / "memory.json"


def load_memory():
    """Load existing memory from the JSON file."""

    if not MEMORY_FILE.exists():
        return {}

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return {}


def save_memory(memory):
    """Save memory to the JSON file."""

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory, file, indent=4, ensure_ascii=False)


def remember_information(key, value):
    """Store a piece of information in persistent memory."""

    key = key.strip()
    value = value.strip()

    if not key or not value:
        return "Error: Memory key and value cannot be empty."

    memory = load_memory()

    memory[key] = {
        "value": value,
        "updated_at": datetime.now().isoformat(
            timespec="seconds"
        )
    }

    save_memory(memory)

    return f"Successfully remembered: {key} = {value}"


def recall_information(query):
    """Retrieve information from persistent memory."""

    memory = load_memory()

    if not memory:
        return "No saved memories found."

    query = query.strip().lower()

    if not query:
        return "Please provide a search query."

    results = []

    for key, details in memory.items():

        value = details.get("value", "")
        searchable_text = f"{key} {value}".lower()

        if query in searchable_text or query == "all":
            results.append(
                f"{key}: {value}"
            )

    if not results:
        return f"No memory found matching '{query}'."

    return "Previously remembered information:\n" + "\n".join(results)


# Test memory independently
if __name__ == "__main__":

    print("\n--- Memory Test ---")

    print(
        remember_information(
            "preferred_currency",
            "USD"
        )
    )

    print(
        recall_information("currency")
    )
