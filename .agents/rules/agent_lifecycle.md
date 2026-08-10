# Agent Lifecycle Rule

All agents in the Multi-Agent OS must adhere to the strict state lifecycle defined below. Agents cannot bypass verification stages.

## Valid State Transitions

1. **Happy Path**
   `INIT -> READY -> RUNNING -> WAITING_VERIFICATION -> COMPLETED`

2. **Error & Recovery Path**
   `RUNNING -> FAILED -> RECOVERING -> RUNNING`

3. **Human Escalation Path**
   `RUNNING -> BLOCKED -> WAITING_HUMAN -> RUNNING (after human input)`

## Verification Gate Enforcement

An agent is **NEVER** allowed to transition directly from `RUNNING` to `COMPLETED`. 
All tasks must transition to `WAITING_VERIFICATION` where independent checks (tests, syntax, security review) are performed by the Orchestrator or a peer agent before the task can be marked `COMPLETED`.
