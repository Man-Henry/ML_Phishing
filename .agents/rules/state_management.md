# State & Checkpoint Management

To ensure continuous operation and recoverability, the Multi-Agent OS relies on persistent state files and checkpoints stored in `.agents/state/` and `.agents/checkpoints/`.

**CRITICAL**: These directories MUST NOT be committed to Git if they contain sensitive session data.

## Persistent State Structure
Every active task must maintain a JSON or YAML state file containing at minimum:
```yaml
task_id: "uuid"
parent_task_id: "uuid or null"
current_phase: "PLANNING | EXECUTION | VERIFICATION"
current_agent: "agent_name"
status: "RUNNING | FAILED | WAITING"
iteration: 2
attempt: 1
completed_steps: ["step1", "step2"]
pending_steps: ["step3"]
failed_steps: []
last_action: "Ran tests"
last_result: "Passed"
next_action: "Review security"
checkpoint: "path/to/checkpoint_file"
requires_human: false
created_at: "timestamp"
updated_at: "timestamp"
```

## Checkpoint Protocol
After completing any significant milestone (a `completed_step`):
1. Validate the output.
2. Save the repository state/diff context into `.agents/checkpoints/`.
3. Update the `updated_at` and `checkpoint` pointer in the state file.

## Resume Protocol
When an agent or the Orchestrator starts/restarts:
1. Load State.
2. Validate the last known checkpoint.
3. If the task is incomplete, RESUME from the last safe checkpoint. Do NOT restart the task from scratch if a valid checkpoint exists.
