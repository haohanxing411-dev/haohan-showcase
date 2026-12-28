"""Standalone demonstration of user approval. No file, network or device operations."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    target: str
    action: str


def simulate(task: Task, approved: bool) -> str:
    if not approved:
        return "Cancelled: nothing executed"
    return f"Simulated execution: {task.action} -> {task.target}"


if __name__ == "__main__":
    task = Task("sample.txt", "prepare a draft")
    assert simulate(task, False) == "Cancelled: nothing executed"
    assert simulate(task, True).startswith("Simulated execution:")
    print(f"Proposed: {task.action} -> {task.target}")
    confirmed = input("Approve simulated task? [y/N] ").strip().lower() == "y"
    print(simulate(task, confirmed))
