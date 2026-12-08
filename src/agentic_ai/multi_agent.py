"""A transparent sequential multi-agent workflow using one shared model."""
from .models import ChatModel


def run_pipeline(model: ChatModel, task: str) -> dict[str, str]:
    roles = {
        "researcher": "Collect the key facts and assumptions for this task.",
        "critic": "Critically review the previous analysis. Identify gaps and risks.",
        "writer": "Produce a clear final answer using the analysis and critique.",
    }
    context = task
    outputs: dict[str, str] = {}
    for role, instruction in roles.items():
        message = model.complete([
            {"role": "system", "content": f"You are the {role}. {instruction}"},
            {"role": "user", "content": context},
        ])
        result = message.get("content") or ""
        outputs[role] = result
        context = f"Original task: {task}\n\nPrevious stage ({role}):\n{result}"
    return outputs
