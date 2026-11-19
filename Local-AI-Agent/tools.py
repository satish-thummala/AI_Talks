
import ast
import csv
import operator
from pathlib import Path
from datetime import datetime


# Project directory
BASE_DIR = Path(__file__).resolve().parent


# -----------------------------------------
# TOOL 1: Calculator
# -----------------------------------------

def calculator(expression):

    """Perform safe mathematical calculations."""

    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
        ast.UAdd: operator.pos,
        ast.USub: operator.neg
    }

    def evaluate(node):

        if isinstance(node, ast.Constant):
            if type(node.value) not in (int, float):
                raise ValueError("Only numbers are allowed.")
            return node.value

        if isinstance(node, ast.BinOp):
            op_type = type(node.op)

            if op_type not in operators:
                raise ValueError("Unsupported operator.")

            left = evaluate(node.left)
            right = evaluate(node.right)

            if op_type == ast.Pow and abs(right) > 10:
                raise ValueError("Exponent is too large.")

            return operators[op_type](left, right)

        if isinstance(node, ast.UnaryOp):
            op_type = type(node.op)

            if op_type not in operators:
                raise ValueError("Unsupported operator.")

            return operators[op_type](evaluate(node.operand))

        raise ValueError("Invalid mathematical expression.")

    try:
        tree = ast.parse(expression, mode="eval")
        result = evaluate(tree.body)

        if isinstance(result, float) and not (
            float("-inf") < result < float("inf")
        ):
            raise ValueError("Result is not finite.")

        return f"Calculation result: {result}"

    except Exception as e:
        return f"Calculation error: {e}"


# -----------------------------------------
# TOOL 2: CSV Reader
# -----------------------------------------

def read_csv_file(file_path):

    """Read a CSV file and generate a basic summary."""

    try:
        path = (BASE_DIR / file_path).resolve()
        path.relative_to(BASE_DIR)

        if not path.is_file() or path.suffix.lower() != ".csv":
            return "Error: CSV file not found."

        with open(path, "r", encoding="utf-8-sig", newline="") as file:

            reader = csv.DictReader(file)
            headers = reader.fieldnames

            if not headers:
                return "Error: CSV file has no headers."

            rows = list(reader)

        summary = [
            f"File: {path.name}",
            f"Total records: {len(rows)}",
            f"Columns: {', '.join(headers)}"
        ]

        # Calculate total revenue if a revenue column exists
        revenue_column = next(
            (h for h in headers if h.lower() == "revenue"),
            None
        )

        if revenue_column:

            total_revenue = sum(
                float(row[revenue_column])
                for row in rows
                if row.get(revenue_column)
            )

            summary.append(
                f"Total revenue: {total_revenue:.2f}"
            )

        summary.append("\nSample records:")

        for row in rows[:5]:
            summary.append(str(row))

        return "\n".join(summary)

    except Exception as e:
        return f"CSV reading error: {e}"


# -----------------------------------------
# TOOL 3: File Search
# -----------------------------------------

def search_files(keyword):

    """Search for files inside the project directory."""

    try:
        results = []

        for path in BASE_DIR.rglob("*"):

            if not path.is_file():
                continue

            if "venv" in path.parts:
                continue

            if keyword.lower() in path.name.lower():
                results.append(
                    str(path.relative_to(BASE_DIR))
                )

        if not results:
            return f"No files found matching '{keyword}'."

        return "Files found:\n" + "\n".join(results[:20])

    except Exception as e:
        return f"File search error: {e}"


# -----------------------------------------
# TOOL 4: Report Generator
# -----------------------------------------

def generate_report(content):

    """Generate and save a text report."""

    try:
        report_dir = BASE_DIR / "reports"
        report_dir.mkdir(exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        report_path = report_dir / f"agent_report_{timestamp}.txt"

        with open(report_path, "w", encoding="utf-8") as file:

            file.write("LOCAL AI AGENT REPORT\n")
            file.write("=" * 40 + "\n\n")
            file.write(content)

        return f"Report successfully saved: {report_path.relative_to(BASE_DIR)}"

    except Exception as e:
        return f"Report generation error: {e}"


# -----------------------------------------
# TEST THE TOOLS
# -----------------------------------------

if __name__ == "__main__":

    print("\n--- Calculator Tool ---")
    print(calculator("2500 * 4 + 1500"))

    print("\n--- CSV Reader Tool ---")
    print(read_csv_file("data/sales.csv"))

    print("\n--- File Search Tool ---")
    print(search_files("sales"))

    print("\n--- Report Generator Tool ---")
    print(
        generate_report(
            "This is a sample report generated by our Python tool."
        )
    )
