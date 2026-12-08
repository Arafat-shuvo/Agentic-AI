"""Simple, inspectable task planning utilities."""
from dataclasses import dataclass, field


@dataclass
class Plan:
    goal: str
    steps: list[str]
    completed: list[str] = field(default_factory=list)

    @property
    def pending(self) -> list[str]:
        return [step for step in self.steps if step not in self.completed]

    @property
    def is_complete(self) -> bool:
        return not self.pending

    def mark_done(self, step: str) -> None:
        if step not in self.steps:
            raise ValueError("Step is not part of this plan.")
        if step not in self.completed:
            self.completed.append(step)


def make_plan(goal: str, steps: list[str]) -> Plan:
    if not goal.strip() or not steps:
        raise ValueError("A plan needs a goal and at least one step.")
    return Plan(goal=goal.strip(), steps=[s.strip() for s in steps if s.strip()])
