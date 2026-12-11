## Agent Orchestration Lab

Pure-Python, deterministic examples of one agent using tools and a small sequential multi-agent handoff. No external LLM or network calls are made: caller-supplied planner functions make behavior testable.

## Setup and run

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest
python -m orchestration.demo
```

The demo is scripted and illustrative, not a production agent framework. Tool access is allowlisted, execution is step-bounded, and actions marked for approval require an explicit `approved=True` signal.

## Intended use and limitations

Use the primitives as a learning example and add idempotency, audit logging, isolation, timeouts, monitoring, and human review before real integrations. The approval flag is an example boundary, not a security sandbox. No tools perform irreversible actions.

## AI-assisted disclosure

Initial implementation and docs were AI-assisted and reviewed against local tests. Tests cover allowlists, step bounds, and approval behavior only; there is no LLM, external tool, or adversarial evaluation. All example tasks are fictional. Review outputs and security boundaries before adaptation.

## License

MIT.
Deterministic single-agent and multi-agent orchestration patterns with bounded tool execution.
