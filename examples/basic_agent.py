"""Run an actual tool-using agent against an OpenAI-compatible API."""
from agentic_ai.agent import Agent
from agentic_ai.models import OpenAICompatibleChatModel
from agentic_ai.tools import default_registry


def main() -> None:
    model = OpenAICompatibleChatModel()
    agent = Agent(model=model, tools=default_registry(), max_steps=5)
    print(agent.run("What is 125 * 48? Use the calculator tool and explain briefly."))


if __name__ == "__main__":
    main()
