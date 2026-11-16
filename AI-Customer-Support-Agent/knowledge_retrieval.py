
import re
from pathlib import Path

KNOWLEDGE_FILE = (
    Path(__file__).parent / "knowledge_base" / "faq.txt"
)


def load_knowledge_base():
    if not KNOWLEDGE_FILE.exists():
        raise FileNotFoundError(
            f"Knowledge base not found: {KNOWLEDGE_FILE}"
        )

    content = KNOWLEDGE_FILE.read_text(encoding="utf-8")

    sections = []
    current_section = []

    for line in content.splitlines():
        line = line.strip()

        if not line:
            continue

        # Identify section headings such as SHIPPING POLICY:
        if re.match(r"^[A-Z][A-Z &_-]+:$", line):
            if current_section:
                sections.append("\n".join(current_section))

            current_section = [line]
        else:
            current_section.append(line)

    if current_section:
        sections.append("\n".join(current_section))

    return sections


def tokenize(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    stop_words = {
        "what", "is", "are", "the", "a", "an",
        "i", "we", "you", "your", "my", "our",
        "do", "does", "can", "how", "when",
        "where", "to", "for", "of", "in", "on",
        "and", "or", "with", "me", "it"
    }

    return set(words) - stop_words


def retrieve_information(query, top_k=2):
    sections = load_knowledge_base()
    query_words = tokenize(query)

    if not query_words:
        return ""

    scored_sections = []

    for section in sections:
        section_words = tokenize(section)

        matching_words = query_words.intersection(
            section_words
        )

        score = len(matching_words)

        if score > 0:
            scored_sections.append((score, section))

    scored_sections.sort(
        key=lambda item: item[0],
        reverse=True
    )

    results = [
        section
        for score, section in scored_sections[:top_k]
    ]

    return "\n\n".join(results)


if __name__ == "__main__":
    question = "How long does standard delivery take?"

    results = retrieve_information(question)

    print("Customer Question:", question)
    print("\nRetrieved Information:")
    print(results)
