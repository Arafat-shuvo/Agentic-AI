"""Run without an API key to verify the tool registry locally."""
from agentic_ai.tools import default_registry


def main() -> None:
    tools = default_registry()
    print("125 * 48 =", tools.execute("calculator", {"expression": "125 * 48"}))
    print("UTC time =", tools.execute("utc_time", {}))


if __name__ == "__main__":
    main()
