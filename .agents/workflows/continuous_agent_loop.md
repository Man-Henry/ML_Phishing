# Continuous Agent Loop Workflow

This workflow defines the standard execution loop for the Multi-Agent OS to ensure tasks are completed reliably and safely.

## Phase 1: Planning (Orchestrator)
1. **Load Task**: Receive the task description.
2. **Load Previous State**: Check `.agents/state/` for any existing state. If found, resume from the last checkpoint.
3. **Inspect Repository**: Check current `git status`, branch, and recent commits.
4. **Build/Update Plan**: Break the task into discrete subtasks.
5. **Select Agent**: Assign the first pending subtask to the appropriate specialized Agent.

## Phase 2: Execution (Specialized Agent)
6. **Execute Subtask**: The assigned agent performs the required work (e.g., editing files, training a model, writing tests).
7. **Local Validation**: The agent runs immediate tests or linters on their changes.
8. **Report**: The agent formats their output using the Communication Protocol (`AGENTS.md`) and transitions to `WAITING_VERIFICATION`.

## Phase 3: Verification (Auditor / Orchestrator)
9. **Security Check (When Required)**: If the task involves sensitive changes (auth, credentials, structural changes), the `Security Auditor` reviews the diff.
10. **Test Execution**: The Orchestrator or a designated agent runs the full test suite.
11. **Save Checkpoint**: If verification passes, the Orchestrator saves a checkpoint to `.agents/checkpoints/`.

## Phase 4: State Update & Routing (Orchestrator)
12. **Update Task State**: Mark the subtask as completed in the persistent state file.
13. **Decide Next Action**:
    - If more subtasks exist: **Repeat** from Step 5.
    - If task is complete: Proceed to Phase 5.
    - If `REQUIRES_HUMAN` is flagged: Pause and wait for user input.

## Phase 5: Finalization
14. **Final Verification**: A final holistic check of the changes.
15. **Finalize**: The Orchestrator outputs the final walkthrough artifact and marks the task state as `COMPLETED`.
