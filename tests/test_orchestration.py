import pytest

from orchestration.core import ApprovalRequired, Tool, run_agent, run_team


def test_agent_uses_allowlisted_tool_and_returns_final():
    def planner(history, allowed):
        if "lookup:" not in history:
            return {"tool": "lookup", "input": "sample"}
        return {"final": "done"}

    answer = run_agent("start", planner, {"lookup": Tool(lambda value: value + "!")})
    assert answer == "done"


def test_rejects_unknown_tool_and_requires_approval():
    with pytest.raises(PermissionError, match="not allowlisted"):
        run_agent("start", lambda *_: {"tool": "delete"}, {})
    tool = {"write": Tool(lambda _: "written", requires_approval=True)}
    with pytest.raises(ApprovalRequired):
        run_agent("start", lambda *_: {"tool": "write"}, tool)


def test_bounds_steps_and_requires_team_member():
    with pytest.raises(RuntimeError, match="max_steps"):
        run_agent("start", lambda *_: {"tool": "echo"}, {"echo": Tool(lambda x: x)}, max_steps=1)
    with pytest.raises(ValueError):
        run_team("question", [])
