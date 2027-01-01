# Two decisions in one workflow

[繁體中文](README.zh-TW.md) · [English home](../README.md) · [Bilingual index](../LANGUAGES.md)

A signed decision may permit a qualified person to request a draft for a specific purpose. The implementation still needs to check the current person, task, source, policy and permitted action every time. An old decision cannot settle a request after a version change or revocation.

## Target design

```mermaid
flowchart TD
    A[Proposal and evidence] --> B{Complete and eligible?}
    B -->|No| C[Stop or remediate]
    B -->|Yes| D[Independent human decision]
    D -->|Declined| C
    D -->|Scoped permission| E[Versioned limits]
    E --> F{Action still in scope?}
    F -->|No| G[Block and escalate]
    F -->|Yes| H[Draft for human review]
    H --> I[Record outcome]
    G --> I
    I -->|Material change| A
    I -->|Next eligible task| F
```

The public software demonstrates parts of the two diamonds separately. There is no connection from a CLI result to an action. A site would need to implement and independently verify identity, authority, isolation, audit storage, rollback and a human fallback before considering operational use.

## Shared records

| Record | What must survive a handoff |
|---|---|
| Application profile | Intended and excluded uses, people, workflow, owner and version |
| Requirements register | Scope, authoritative source, date, obligation and applicability rationale |
| Risk and impact register | Affected people, hazard, mitigations, remaining risk and accountable owner |
| Competency and authorization record | Role, scope, evidence, expiry and revocation |
| Evidence package | Exact version, test conditions, results, subgroup gaps and limitations |
| Decision record | Decision maker, boundaries, conditions, dissent, stop rules and review date |
| Change or incident record | Trigger, action, recovery, corrective work and revalidation |

## Applying the six-step agent loop

| Step | Permitted design | Control to test |
|---|---|---|
| Generate | Draft a task within an existing mandate | Reject any new purpose, data source or tool without review |
| Evaluate | Use rules and a reviewer independent of the generator | Introduce a mismatched specimen and check refusal |
| Remember | Retain approved evidence references and versioned findings | Exclude raw clinical context from shared memory |
| Schedule | Select only eligible tasks | Recheck revocation, expiry and remaining budget on dequeue |
| Optimize | Propose a versioned change against a fixed baseline | Reproduce regressions on held-out cases before human approval |
| Recur | Start a fresh task with current restrictions | Prevent stale approval, unbounded retries and self-granted privileges |

This is a design specification. The supplied replay evaluates isolated events and does not schedule tasks, update memory, call a model or modify instructions. The caller supplies the current policy and available step count. The replay neither authenticates these inputs nor decrements a persistent budget.

## A worked change

A draft-only tool gains a notification feature. Keep notification disabled. Update the application profile and risk register, review the new recipient and data flow, and specify a separate authorization condition. Add a regression fixture for a denied notification. Seek a new decision with evidence of the control. If the change fails, restore the earlier baseline and retain the incident record.

The [change form](../templates/CHANGE_RETRAINING_REVALIDATION.md) and [decision record](../templates/DECISION_RECORD.md) support this handoff.

## Boundary between the loops

The [RC9 simulation](../profiles/agentic-ai/profile.en.md) separates pending jobs, review holds, revocation and downstream receipts. An offline improvement loop uses reviewed evidence to propose changes. Both refer to a decision ID. A candidate cannot update active permissions.
