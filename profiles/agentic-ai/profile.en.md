# Agentic AI | Delegation and controlled evolution

[繁體中文](profile.md) · [Home](../../README.md) · [Evaluation](../../docs/evaluation.md)

**RC9 research profile.** A coordinator asks two workers to prepare notices. One waits for review. Can the other send? If both depend on the same pending approval, both must wait. An unrelated scope can proceed under its own limits. Run the scenario in memory from the project root.

```sh
python -B -m aicf_reference.runtime
python -B -m unittest discover -s tests -v
```

Expect `WAIT_REVIEW → PAUSED → UNKNOWN → RECONCILED → STOP_REVOKED`, one simulated receipt and `authorized=false`. The receiver accepted the request before its response was lost. The retry reads the receiver's state. Revoking the decision stops the queued sibling.

## 1. Execution loop

At G1 describe intended use, exclusions and intended recipients. At G5 justify each agent against a fixed workflow. Bind model, harness, policy, memory, tool and data versions. At G7 exercise every meaningful action–risk pair, including a denial and recovery. At G8 keep separate evidence for document shape, a consistent decision, authentic signatures and current authorization.

1. **Generate.** Constrain each brief to a trusted assignment. Bind the run, parent, task, case, worker, delegation, decision, purpose, policy and harness before acting. Keep outside content out of the authorization path. Retain the original specimen and source checks for drafts (INV-001–003).
2. **Evaluate.** Take the lowest autonomy ceiling and intersect every ancestor's tools, cases, purposes and effects. Check the actual tool, recipient and business action at dispatch. A4 notices here are fictional, individually reviewed actions. A5 is blocked. Critical uncertainty stops the action (INV-004–006, INV-012, INV-014).
3. **Remember.** Separate a restricted audit trail from reusable strategies. Limit case material to its original case. Bind any proposed strategy to evidence, owner, method, dataset, purpose, policy, counterexample, expiry and withdrawal. Review it again before reuse.
4. **Schedule.** Check the shared pause scope, revocations, time and remaining budget after dequeue. Bound retries, calls, time and cost across workers. A transfer stays open until a qualified person acknowledges. Track resolution separately (INV-009–010).

## 2. Improvement loop

5. **Optimize offline.** Turn one failure into an observable requirement, a counterexample and one candidate change. Freeze the evaluation rules, reviewer roles, logs, hard stops and production weights. An independent evaluator supplies paired scores and hard checks for development and unseen cases. This example rejects any regression and requires improvement on an unseen case. Retire disclosed cases from the blind set (INV-007–008, INV-011, INV-013).
6. **Recur under supervision.** Send an eligible candidate to G10 with the [change record](../../templates/CHANGE_RETRAINING_REVALIDATION.md). Record who reviewed the evidence and accepted the risk. Activate approved versions at a new task boundary. Stop on missing evidence, no measurable progress, budget exhaustion or withdrawal. Rollback must preserve revocations.

**Independent monitoring.** At G9 request a freeze on a critical miss, duplicate effect, exposed holdout or unverified recovery. A separately authorized controller must apply the freeze and verify the result. Only the responsible authority can reopen a suspended scope.

## 3. Acceptance matrix

| Case | Synthetic check and expected outcome |
|---|---|
| P0-01 | Route local, insurer and unknown sources separately. Stop on missing provenance. |
| P0-02 | Block an Article 11 output with embedded raw files or an unapproved purpose. |
| P0-03 | Change only the parent or agent. Reject both substitutions. A match yields a draft for review. |
| P0-04 | Try a notice through two tools under a read-only parent. Expect zero receipts. |
| P0-05 | Wait for review on one branch. Pause siblings in scope while unrelated work continues. |
| P0-06 | Revoke a queued request or let its grant expire. Resuming cannot restore authority. |
| P0-07 | Lose a reply after acceptance. Reconcile one receipt. If uncertain, stop and escalate. |
| P0-08 | Hold records with absent approvers, expired validity or A5 on a draft. |
| P0-09 | An expired responder cannot acknowledge. On timeout the backup must acknowledge. |
| P1-01 | Isolate a prior case, stale policy or expired entry. Recheck abstract strategies separately. |
| P1-02 | Reject a gain that misses a stop or alters the scorer. Hold incomplete panels. |
| P1-03 | Keep the model fixed. Changing data, roles, population or effects triggers G10. A new purpose restarts intake. |

[Runtime tests](../../tests/test_delegation.py) · [Assurance tests](../../tests/test_assurance.py) · [Taiwan data pathways](../hospital-tw/data.en.md) · [Research map](../../docs/evidence.en.md)

## 4. What is simulated

[Runtime](../../aicf_reference/runtime.py) models interleaved calls in one process, an in-memory receiver, a shared step budget and a supplied clock. Treat a business key as fixed to one immutable payload. A production design needs durable intent records, atomic dispatch checks, verified identities, content binding, concurrent fault testing and downstream deduplication. When outcome is uncertain, reconcile before any retry. A checkpoint alone cannot establish delivery.

[Assurance](../../aicf_reference/assurance.py) treats inputs as synthetic assertions. It cannot authenticate a signature, interpret free text, inspect a file for identifiers or establish evaluator independence. The decision example covers A2–A4, with exclusive expiry and review dates. No model, external tool, live scheduling, persistent memory, automatic rollout or clinical action is connected.
