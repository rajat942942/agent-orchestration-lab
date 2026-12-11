from orchestration.core import Tool, run_agent, run_team


def planner(history: str, allowed: list[str]) -> dict[str, str]:
    if "lookup:" not in history:
        return {"tool": "lookup", "input": "fictional handbook"}
    return {"final": "A scripted agent completed the lookup."}


def main() -> None:
    result = run_agent(
        "Find an example.",
        planner,
        {"lookup": Tool(lambda query: f"Local result for {query}")},
    )
    team = run_team("Explain the sample", [lambda _: "Research note", lambda _: "Review note"])
    print({"single_agent": result, "multi_agent_notes": team})


if __name__ == "__main__":
    main()
