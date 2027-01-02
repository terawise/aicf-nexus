# VITAL-AI

[繁體中文](06_VITAL_AI.md) · [English home](../README.md) · [Bilingual index](../LANGUAGES.md) · [Review rules](catalog.en.md)

*Verifiable, Isolated, Typed, Auditable and Layered AI Runtime Architecture*

## Executive summary

VITAL-AI enforces limits outside the model using typed objects, a policy decision point, tools classified by external effect, executable checks, human review, an audit trail and recovery controls. It receives the approved FORGE baseline and GRACE decision. It cannot increase its own autonomy.

## 1. Four areas of runtime responsibility

| Area | Main components | Responsibility |
|---|---|---|
| Semantic control | Workspace, typed objects, context assembly and policy decision point (PDP) | Bind task, data, permissions and policy. |
| Knowledge and logic | Knowledge base, terminology, rules and Clinical Quality Language | Track sources, versions and executable logic. |
| Capability and verification | Registries for skills and tools, verifier | Limit tools, verify each step and hand off to a human. |
| Evidence and learning | Audit ledger, evidence archive and change process | Preserve traces, overrides, incidents and candidate improvements. |

Tool permissions and verifiers can block a consequential action even if the model recommends it. Keep enough evidence to reconstruct permitted actions as well.

## 2. Classify effects

Inspect what the actual tool can change and how reversible that change is. A chat interface able to reschedule an appointment or notify a patient carries the corresponding operational risk. Match permissions, review, logging and rollback to each effect.

| Level | Effect |
|---|---|
| S0 | Reasoning or formatting |
| S1 | Read-only access |
| S2 | Draft |
| S3 | Reversible write |
| S4 | High-impact trigger |

Controls become stricter as impact increases. Automatic S4 execution is prohibited by default. Any exceptional pathway would require explicit regulatory grounds, approval at the highest level, two human reviewers and immediate shutdown capability.

## 3. Fourteen invariants

Enforce each invariant in software and configuration. Require tests and runtime evidence for each. These are architectural requirements to verify separately. The [offline examples](evaluation.md) cover only a subset.

| ID | Required behavior |
|---|---|
| INV-001 | Bind each output to a task, source, version and decision ID. |
| INV-002 | Represent clinical data as typed objects. |
| INV-003 | External content cannot gain authority to issue instructions automatically. |
| INV-004 | Deny any tool that lacks explicit permission. |
| INV-005 | Check effects and obtain required human review before writes, notifications and triggers. |
| INV-006 | Only GRACE-AI can grant autonomy. |
| INV-007 | Freeze production model weights by default. |
| INV-008 | Version, test and approve changes to policies, rules and skills. Provide rollback. |
| INV-009 | Limit steps, time, cost and external calls for every task. |
| INV-010 | Prevent the system from disabling human review, shutdown, masking or audit controls. |
| INV-011 | Human overrides and incidents may only generate proposals for improvement. |
| INV-012 | Block execution after a serious incident or when evidence loses validity. |
| INV-013 | Protect critical components, use held-out validation and run regression tests for interface or harness changes. |
| INV-014 | Abstain, restrict capability or hand off to a person when essential evidence is missing. |

## 4. Standard execution sequence

1. Receive a task and verify identity and purpose.
2. Assemble typed context and identify approved candidate skills.
3. Have the PDP check user, data, tool and autonomy against the current decision record.
4. Only after permission, invoke the allowed tool in isolation.
5. Verify the result using a schema, rules or human review. Abstain, escalate or proceed according to the evidence.
6. Commit only an authorized result and retain a tamper-resistant audit record.

Stop, reduce scope or hand off on uncertainty or failure. The model has no authority to invent exceptions.

## 5. Authorization and the hospital profile

Translate CARE roles and grants into identity and access rules, feature controls and data scopes. Enforce the same restrictions users see on tool cards and procedures. Check tool approval, current qualifications, role, data and completion of human review. On expiry, reassignment or suspension, immediately limit or refuse access pending review. A reminder alone cannot restrict a tool.

## 6. Release handoff

Accept only versions covered by the FORGE release dossier and GRACE decision. Pin models, data, prompts, retrieval sources, skills, tools and policy. Include approved tools, effects, roles and permissions, monitoring, shutdown, rollback, manual fallback and contacts. Treat deviations from the approved baseline as unapproved changes and stop or reopen review.

## 7. Minimum implementation

Provide a PDP, approved skill and tool register, least privilege, human review, structured audit records, a stop mechanism and manual alternatives. For agents and write-capable features, evaluate and log each call separately. Rehearse suspension of an application, skill, model or supplier, and rehearse manual fallback and rollback.

## 8. Threats and tests

Check for failed controls under identity misuse, excess authority, prompt injection, sensitive data exposure, untrusted documents, supplier changes, tool misuse, missing evidence, fabricated output and incorrect writes. Include extended-task drift, uncontrolled loops, exhausted resources, incomplete logs, shutdown, recovery and continuity. Check the actual effects as well as the model’s response.

## 9. Limitations

Runtime controls can enforce a defined policy. Decisions about law, clinical benefit and tolerable risk belong to accountable reviewers. When the upstream decision is incomplete, block execution or refer it for review. This is a reference architecture. Each site needs additional engineering and validation. It provides neither medical device authorization nor certification of clinical safety.

### RC9 implementation notes

Check each delegated effect at dispatch. Verify the downstream state before retrying uncertain work. [Checks](../profiles/agentic-ai/profile.en.md)
