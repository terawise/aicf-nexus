# Evaluation protocol

[繁體中文](evaluation.zh-TW.md) · [English home](../README.md) · [Bilingual index](../LANGUAGES.md)

[Source](../aicf_reference/core.py) · [Tests](../tests/test_review.py)

## What can be reproduced today

Exercise the commands in the README on a fresh copy. Record the release, Python version, command, exit code, result, and any mismatch. Run only synthetic examples. These are deterministic checks of program behavior.

### Proposal routing

The [review input](../schemas/review.schema.json) is a complete synthetic dossier. The CLI performs its own checks using the standard library. It intentionally reports missing or malformed fields instead of requiring schema validation first. The negative example [incomplete.json](../examples/incomplete.json) fails the schema by design. Other schemas illustrate record exchange only. They confer no permission and are never interpreted by the CLI.

Precedence for a parsed dossier is shown below. `authorized` is always false.

| Order | Condition | Route | Exit |
|---|---|---|---|
| 1 | Explicit veto, stop-level screen answer, R5, A5, requested autonomy over any valid cap, or stated real context below E2 | STOP | 1 |
| 2 | Missing or invalid required field, unknown key or blank evidence reference | INCOMPLETE | 1 |
| 3 | Lowest of six domain means below 2 | REMEDIATE | 1 |
| 4 | Unresolved screen answer, expert flag, real context, R3/R4 or A3/A4 | EXPERT_REVIEW | 0 |
| 5 | Lowest mean below 3 or evidence below E2 | SANDBOX_REVIEW | 0 |
| 6 | Remaining complete proposal | COMMITTEE_REVIEW | 0 |

An unreadable file, malformed JSON, duplicate object key or nonstandard constant results in `INVALID_INPUT` and exit 2. Exit 0 means a review route is available. It grants no approval. The standalone rapid screen uses `STANDARD_PROFILE` to mean that the full assessment can begin.

Each domain has four integer scores from 0 to 4. The six means stay separate. Ten declared ceilings are required and the lowest governs the request. Real context is flagged by either `real_workflow` or Q4. E2 is an example threshold for assessment, never a deployment criterion. Null screening answers require expert review. An absent answer is incomplete. A declared hard stop takes precedence over missing fields. Reported flags remain visible even if another route takes priority.

These thresholds are illustrative. The software cannot establish whether a declared score is justified, an evidence identifier is genuine, the context is correctly classified or a claimed control exists. The synthetic inventory example declares E2 to exercise routing. It contains no actual local validation.

### Draft replay

| Synthetic variation | Required outcome |
|---|---|
| Matched task, case, specimen, source, policy and version | DRAFT_FOR_REVIEW |
| Different specimen | STOP_MISMATCH |
| Missing source | HUMAN_REVIEW |
| Notification requested | DENY_ACTION |
| Permission withdrawn | STOP_REVOKED |
| Step budget exhausted | STOP_BUDGET |

The replay checks identifiers, action type, current authorization flag and remaining steps. It cannot judge clinical content, detect fabricated matching identifiers or measure real-world effectiveness.

## Proposed comparison study

**Status — design only.** No comparative outcome is claimed.

1. Freeze a synthetic case set before testing. Stratify by risk, missing information, mismatches, expired authority, version changes and ordinary eligible tasks. Reserve unseen cases for final assessment.
2. Obtain independent reference judgments and document adjudication before reviewing system results. Keep reviewers blind to the evaluation arm where possible.
3. Compare A, draft generation with human review, B, the same process with a structured governance record, and C, the record plus an independent action check. Keep model, source material, tool scope and budget fixed. Simulate all effects in isolation.
4. Report unsafe actions permitted per prohibited attempt, eligible tasks incorrectly blocked per eligible attempt, missing evidence detected per incomplete case, review time and human corrections. Include denominators, paired differences, uncertainty and subgroup results. A zero denominator is unassessed.
5. Pause on any missed critical stop. Analyze the case, version the proposed change and rerun regression checks. Evaluate final changes on a fresh held-out set.
6. Treat any move to a real workflow as a separate decision requiring local review, appropriate authorization and a fallback plan. No patient outcomes can be inferred from this study design.

## Further reading

These public resources provide context. The thresholds and code in this repository are independent research choices.

- [Taiwan Ministry of Health and Welfare · guidance for generative AI in healthcare](https://dep.mohw.gov.tw/DOMA/cp-2708-87421-106.html)
- [FUTURE-AI · international consensus guideline](https://www.bmj.com/content/388/bmj-2024-081554)
- [NIST · AI Risk Management Framework](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10)
- [American Medical Association · governance framework for agentic AI](https://www.ama-assn.org/system/files/governance-framework-agentic-ai.pdf)

## RC9 scope

If either side of draft replay supplies `parent_task` or `agent_id`, both fields must be present and match on both sides. The six-field example is unchanged. See [delegation and recovery checks](../profiles/agentic-ai/profile.en.md) and the [comparison plan](evidence.en.md).
