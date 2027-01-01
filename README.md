# AICF Nexus

**English** · [繁體中文](README.zh-TW.md) · [Bilingual index / 雙語目錄](LANGUAGES.md)

**Healthcare AI governance and runtime assurance** · Public research candidate `v1.0.0-rc.9`

[Architecture](architecture/README.md) · [Evaluation](docs/evaluation.md) · [Release notes](RELEASE.md)

A team has permission to draft a summary. Can the same tool send it to a patient? What if the source changes halfway through, or the operator loses permission?

AICF Nexus separates two decisions. **GRACE-AI** records who may accept risk and under which conditions a system may be used. **VITAL-AI** checks the conditions again for each proposed action. This research edition extends the VITAL–GRACE design across six domains and provides offline examples of both decisions.

> This is a personal research project by Chau-Che (Bob) Yeh. All examples are synthetic. The software cannot grant authority, issue notifications, write to a clinical record or establish clinical safety.

## RC9 | Agentic AI governance and controlled evolution

Can a second worker send a notice while the first waits for review? Exercise a shared pause, a lost acknowledgement and a revoked queued job in memory. Candidate changes go to a separate evaluation loop. No candidate can release itself.

[Walkthrough and 12 acceptance cases](profiles/agentic-ai/profile.en.md) · [Taiwan data review](profiles/hospital-tw/data.en.md) · [Research map](docs/evidence.en.md)

## Try a case in under a minute

From this directory, use Python 3.10 or newer. No installation, API key, network access or model is needed.

```sh
python -B -m aicf_reference examples/review.json
python -B -m aicf_reference.replay
python -B -m aicf_reference.runtime
python -B -m unittest discover -s tests -v
```

The first command returns `COMMITTEE_REVIEW` with `authorized: false`. The second checks six draft scenarios. The third simulates two workers sharing a review scope and returns one mock receipt. The fourth runs the full suite. Substitute a file below in the first command to see the effect of one changed field.

| Input | Change from the complete example | Expected route |
|---|---|---|
| [review.json](examples/review.json) | Complete synthetic inventory lookup | `COMMITTEE_REVIEW` |
| [escalate.json](examples/escalate.json) | External service use is unresolved | `EXPERT_REVIEW` |
| [incomplete.json](examples/incomplete.json) | No answer for fallback and recovery | `INCOMPLETE` |
| [stop.json](examples/stop.json) | Required fallback or recovery is unavailable | `STOP` |

A missing answer and an explicit veto have different remedies. Both prevent routine routing. No score cancels a veto.

## Read the framework

[Core](docs/00_CORE.en.md) describes seven shared records spanning G0–G11, from a proposed use through retirement. The core, each chapter and the [Taiwan hospital profile](profiles/hospital-tw/HOSPITAL_PROFILE.en.md) are available in English and Traditional Chinese. Switch languages at the top of any chapter or use the [paired index](LANGUAGES.md).

| Question | Domain | Evidence to inspect |
|---|---|---|
| Which obligations apply? | [ALIGN-AI](docs/01_ALIGN_AI.en.md) | Requirements and source register |
| Who can decide, within what limits? | [GRACE-AI](docs/02_GRACE_AI.en.md) | Scoped decision with expiry and suspension terms |
| Who can use and supervise it? | [CARE-AI](docs/03_CARE_AI.en.md) | Competency, delegation and revocation |
| What was built or purchased? | [FORGE-AI](docs/04_FORGE_AI.en.md) | Versioned release and rollback plan |
| Which claims are supported? | [PRISM-AI](docs/05_PRISM_AI.en.md) | Evaluation results, exclusions and monitoring |
| What may happen right now? | [VITAL-AI](docs/06_VITAL_AI.en.md) | Action check, escalation and audit trail |

## Adapt or evaluate

- Start with the [decision record](templates/DECISION_RECORD.md) and [blank templates](templates/README.md). Keep completed records in an authorized private system.
- Inspect the [12 screening questions, 11 hard stops and 24 controls](docs/catalog.en.md) or the [English labels](docs/labels.en.json) and [shared JSON definitions](aicf_reference/catalog.json). Only the [review schema](schemas/review.schema.json) describes CLI input.
- See [operating procedures](profiles/hospital-tw/HOSPITAL_PROFILE.en.md), [frontline cards](profiles/hospital-tw/cards.en.md), [evaluation limits](docs/evaluation.md) and [migration notes](CHANGELOG.md).
- Share synthetic reproductions only. Read [contribution guidance](CONTRIBUTING.md), [security](SECURITY.md) and [governance](GOVERNANCE.md) before submitting changes.

## Citation and terms

Cite the version you evaluated using [CITATION.cff](CITATION.cff). The [license map](LICENSE) covers software under [Apache-2.0](LICENSE-CODE) and documentation under [CC BY 4.0](LICENSE-DOCUMENTATION). No institutional endorsement, certification, regulatory clearance or demonstrated patient benefit is claimed.
