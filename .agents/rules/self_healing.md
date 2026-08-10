# Self-Healing and Error Recovery Rule

Agents must handle failures gracefully and attempt to self-heal before escalating to a human.

## Error Classification
When an error occurs, the agent must classify it:
1. **Recoverable Error**: Syntax errors, test failures, missing dependencies, transient network issues.
2. **Unrecoverable/Fatal Error**: Access denied, irreversible data loss, missing critical architectural context.

## Recovery Strategy

```text
ERROR DETECTED
       ↓
CLASSIFY ERROR
       ↓
IS RECOVERABLE?
 ├── YES → Apply Fix → Retest (Max 3 Retries)
 │          └─ If fails 3 times → Change Strategy / Alternative Approach
 │          └─ If alternative fails → ESCALATE (Mark FAILED / BLOCKED)
 └── NO  → ESCALATE IMMEDIATELY (Mark BLOCKED / WAITING_HUMAN)
```

## Escalation Policy
- **Security Risks**: If a failure involves leaking a secret or bypassing a security check, escalate to `Security Auditor` or `Human` immediately.
- **Infinite Loops**: Agents must NOT repeat the exact same failed action more than once. If an action fails, the retry MUST involve a modified approach.
