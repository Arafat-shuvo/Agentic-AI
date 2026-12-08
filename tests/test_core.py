import pytest

from agentic_ai.memory import ConversationMemory
from agentic_ai.planning import make_plan
from agentic_ai.rag import Document, SimpleRetriever
from agentic_ai.tools import calculator, default_registry


def test_calculator():
    assert calculator("(10 + 2) * 3") == 36


def test_calculator_rejects_code():
    with pytest.raises((ValueError, SyntaxError)):
        calculator("__import__('os').system('echo unsafe')")


def test_registry_returns_result():
    assert '"result": 42' in default_registry().execute("calculator", {"expression": "6 * 7"})


def test_memory_is_bounded():
    memory = ConversationMemory(max_messages=2)
    memory.add("user", "one")
    memory.add("assistant", "two")
    memory.add("user", "three")
    assert len(memory.get()) == 2
    assert memory.get()[0]["content"] == "two"


def test_plan_progress():
    plan = make_plan("Build agent", ["Design", "Implement"])
    plan.mark_done("Design")
    assert plan.pending == ["Implement"]
    assert not plan.is_complete


def test_retriever():
    retriever = SimpleRetriever([Document("RAG retrieves documents", "a"), Document("Agents use tools", "b")])
    assert retriever.search("RAG documents")[0].source == "a"
