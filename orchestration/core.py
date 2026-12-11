"""A small allowlisted, bounded tool runner and sequential agent team."""

from dataclasses import dataclass
from typing import Callable


class ApprovalRequired(PermissionError):
    """Raised when a tool needs approval that was not provided."""


@dataclass(frozen=True)
class Tool:
    function: Callable[[str], str]
    requires_approval: bool = False


def run_agent(
    prompt: str,
    planner: Callable[[str, list[str]], dict[str, str]],
    tools: dict[str, Tool],
    *,
    max_steps: int = 4,
    approved: bool = False,
) -> str:
    if max_steps < 1:
        raise ValueError("max_steps must be positive")
    history = prompt
    for _ in range(max_steps):
        action = planner(history, list(tools))
        if "final" in action:
            return action["final"]
        name = action.get("tool", "")
        if name not in tools:
            raise PermissionError(f"Tool is not allowlisted: {name}")
        tool = tools[name]
        if tool.requires_approval and not approved:
            raise ApprovalRequired(f"Approval required for tool: {name}")
        result = tool.function(action.get("input", ""))
        history += f"\n{name}: {result}"
    raise RuntimeError(f"Agent exceeded max_steps={max_steps}")


def run_team(question: str, agents: list[Callable[[str], str]]) -> list[str]:
    if not agents:
        raise ValueError("At least one agent is required")
    notes = []
    for agent in agents:
        notes.append(agent(f"Question: {question}\nPrevious notes: {notes}"))
    return notes
