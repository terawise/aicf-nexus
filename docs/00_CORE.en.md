# AICF Nexus Core

[繁體中文](00_CORE.md) · [English home](../README.md) · [Bilingual index](../LANGUAGES.md) · [Review rules](catalog.en.md)

*Trustworthy Healthcare AI Knowledge and Assurance System*

## Executive summary

A hospital considering an AI application needs answers to six questions. Which requirements apply? Who can decide? Who is qualified to do the work? How will the team build or acquire the system safely? What evidence supports the intended use? What will restrict and record each action?

AICF Nexus assigns these questions to six assurance domains. A common lifecycle, shared evidence and decision records connect them. The [Taiwan hospital profile](../profiles/hospital-tw/HOSPITAL_PROFILE.en.md) turns the design into procedures, checklists, tool cards and access controls that hospitals can adapt.

## 1. How the framework fits together

Consider an AI system that drafts clinical summaries. ALIGN identifies requirements for the data, medical record and supplier. GRACE defines permitted uses and autonomy. CARE specifies who may operate and review the system. FORGE manages integration, versions and release. PRISM evaluates summary quality and human factors. VITAL restricts data access, enforces review and records events at runtime. A model may produce accurate summaries while the workflow still lacks an accountable reviewer or a way to stop an incorrect write.

Five structures keep the work connected.

1. **Core foundation** defines common principles, vocabulary, rules and responsibilities.
2. **Six assurance domains** separate professional judgments and specify what each team hands on.
3. **Lifecycle gates** follow an application from concept to retirement, G0–G11.
4. **Shared evidence** connects the seven records in section 3.
5. **Implementation profiles** adapt the framework to a setting. The first covers hospitals in Taiwan.

| Domain | Question | Principal outputs |
|---|---|---|
| [ALIGN-AI](01_ALIGN_AI.en.md) | Which obligations apply? | Requirements register, applicability decisions and control mapping |
| [GRACE-AI](02_GRACE_AI.en.md) | Who accepts risk, for what purpose and under what limits? | Risk and autonomy levels, hard stops and decision record |
| [CARE-AI](03_CARE_AI.en.md) | Who can perform and supervise each task? | Role catalog, competency passport, authorization and renewal |
| [FORGE-AI](04_FORGE_AI.en.md) | How will the system be delivered and retired? | Charter, engineering artifacts, G0–G11 gates and release dossier |
| [PRISM-AI](05_PRISM_AI.en.md) | What supports a claim and keeps it valid? | Assurance claims, E0–E5 evidence and monitoring plans |
| [VITAL-AI](06_VITAL_AI.en.md) | Is this action permissible now? | Runtime policy, tool checks, fourteen invariants and audit trail |

## 2. Nine design principles

**Trust comes first.** Retain the ability to verify outcomes, assign responsibility and recover from failure when improving convenience, throughput or cost. Each principle should change a decision, test, permission or operational response.

### 2.1 Dual assurance

GRACE considers purpose, responsibility, obligations, evidence and acceptable risk before a system enters use. VITAL checks the present data, user, tools, consequences and human review at the time of action. Permission to deploy a drafting tool cannot authorize every action it could perform.

### 2.2 Separate feedback loops

A runtime check may stop an action in seconds. Supervisors examine overrides and incidents over hours or days. Governance bodies reconsider policy over weeks or quarters. A faster loop may choose a safer action. Only the responsible authority may widen an approved purpose or grant more autonomy.

### 2.3 Separation of duties

Name the proposer, clinical safety owner, IT and security leads, independent evaluator and risk owner. Small teams can combine roles if clinical safety, independent assessment and risk acceptance remain distinguishable in the record. Arrange a second review where interests overlap.

### 2.4 Improve the operating environment first

Examine data contracts, tool scope, prompts, knowledge sources, skills, validators and permissions before changing model weights. Test changes individually so reviewers can attribute effects and restore the previous state. Treat changes to weights, purpose or autonomy as material changes.

### 2.5 Abstain when evidence is insufficient

When necessary facts are absent, sources conflict or uncertainty is too high, expose the gap, identify the next reviewer and provide a manual path. Abstaining, reducing scope and handing off are valid outcomes.

### 2.6 Match deployment to readiness

Start with a sandbox, read-only access, drafts or a limited pilot. Expand only as staff competence, governance, engineering, evidence, monitoring and recovery support it. A deadline or allocated budget cannot unlock a high-risk action.

### 2.7 Measure value and adoption

Track clinical or operational outcomes, adoption, overrides and their reasons, manual rework, staff burden, costs and unintended effects. Limited value can justify restricting, redesigning or retiring a system even when safety checks pass.

### 2.8 Turn requirements into controls

Trace each requirement through a decision, control, executable procedure or system rule, and evidence. For example, a restriction on external processing of medical records should affect the approved tool list, input fields, access rules, monitoring and audit records. Frontline staff, engineers and auditors should each be able to check their part.

### 2.9 Show the detail each role needs

Frontline staff need approved uses, permitted data, review duties and instructions for exceptions. Governance and engineering teams need the complete risk model, evidence and change history. Keep each short instruction traceable to its rationale.

## 3. Shared vocabulary and records

Give each decision an identifier, version, owner and links to related records. A short concept description grows into a release profile containing data flows, exclusions, versions, monitoring and stop criteria. Amend the relevant records after a change or incident so the history remains connected.

| Record | Minimum content |
|---|---|
| Application profile | Purpose, exclusions, users, affected people and workflows, data, model, supplier and expected benefit |
| Requirements register | Applicable rules, standards and contracts, sources, authority, owner and review date |
| Risk and impact register | Affected parties, hazards, risk, controls, remaining risk and person accepting it |
| Competency and authorization record | Role, supporting evidence, permission, expiry, restrictions and revocation |
| Evidence package | Validation, tests, human factors, equity, security, monitoring, limitations and version |
| Decision record | Admission, restrictions, pilot, operation, suspension, review and reasons |
| Change or incident record | Change, event, cause, recovery, corrective and preventive action (CAPA), revalidation and reinstatement |

## 4. Assurance claims and decision rules

A claim must be possible to challenge. Specify the population, setting, version, assumptions, evidence and limitations. A claim about a particular release drafting summaries for adult outpatients under human review needs reassessment if any of those conditions changes.

| ID | Claim to substantiate |
|---|---|
| AC-1 | Applicable obligations have been identified and translated into controls. |
| AC-2 | The purpose, accountability, risk acceptance and autonomy decision are justified. |
| AC-3 | Operators, reviewers and approvers have the necessary competence and authority. |
| AC-4 | Procurement, development, training, integration, release and change are controlled. |
| AC-5 | Evidence matches the intended use, population, setting and version. |
| AC-6 | The running system can be restricted, monitored, stopped and restored. |

### 4.1 Explaining the decision

**Deployment confidence ≈ alignment × governance × competence × lifecycle engineering × evidence × runtime safety.** This expression illustrates dependence on all six domains. It has no statistical interpretation. Do not multiply scores to approve a proposal.

1. Resolve any hard stop by stopping, restricting scope or requesting corrective evidence.
2. Apply the lowest of the ten autonomy ceilings in [GRACE section 5](02_GRACE_AI.en.md).
3. Use scores to locate gaps. A high score cannot cancel a veto.
4. Record the accountable decision, scope, restrictions, expiry, monitoring, stop and review conditions.

## 5. Lifecycle gates G0–G11

Teams may revisit gates, especially G4, G6 and G7. Each transition needs an owner, evidence and a decision. Assess obligations early, while changes to funding, contracts and data flows are still feasible.

| Gate | Decision | Record to retain |
|---|---|---|
| G0 Concept | What problem justifies AI? Consider alternatives and expected value. | Use case, intended and excluded uses |
| G1 Preliminary review | What legal, data or patient safety constraints precede commitments? | Intake, initial AI and privacy impact assessment and accountable roles |
| G2 Charter | Who owns evaluation, security, change and exit? | Charter, responsibility matrix and governance baseline |
| G3 Requirements and risk | What hazards, human factors and threats must acceptance tests cover? | Requirements, risk register and test strategy |
| G4 Data and knowledge | Are the sources permitted, representative and versioned? | Data and knowledge cards, lineage, terms and split |
| G5 Architecture and sourcing | Build, buy or partner? How can the site exit? | Architecture, contracts, controls and bill of materials |
| G6 Development and training | Can the team reproduce and secure the build? | Code, model, prompts, retrieval, skills and experiment settings |
| G7 Validation and pilot | Do technical, clinical, usability and security tests support a limited trial? | PRISM evidence package and decision to proceed or stop |
| G8 Release | Are permissions, monitoring, rollback and manual fallback ready? | Release dossier and decision record |
| G9 Operation | How are performance, drift, overrides, incidents, adoption and costs changing? | Dashboard, incident history and reviews |
| G10 Change | What needs regression testing, retraining, revalidation or renewed approval? | Impact assessment and regression evidence |
| G11 Retirement | Have access, retention and supplier exit been addressed? | Retirement record, archive and lessons learned |

## 6. Implementation profiles

A profile can change forms, assignments, procedure names and presentation of thresholds. It may strengthen controls. It must retain every core claim and hard stop.

### 6.1 Taiwan hospital profile

Four levels turn professional judgments into actions that staff can perform and auditors can trace.

1. Policies, responsibilities, committees and admission rules.
2. Procedures, five questions and cards for each tool.
3. Screening, control packages, specialist review and decision summaries.
4. Permissions, versions, logs, monitoring, incidents and audit evidence.

### 6.2 Agentic AI

The [agentic profile](../profiles/agentic-ai/profile.en.md) adds synthetic delegation, recovery and controlled change checks. Apply it alongside a local profile when agents share a decision, use tools or propose changes.

### 6.3 Other profiles under consideration

Future profiles could cover medical devices and software as a medical device (SaMD), clinical research, vendor or cloud procurement and cross-hospital collaboration. Device projects need design control, clinical evaluation and post-market monitoring. These profiles remain proposals.

## 7. Relationship to ISO/IEC 42001 and related frameworks

An AI management system (AIMS) governs the organization. AICF Nexus describes evidence and decisions within healthcare projects. ALIGN maintains a high-level mapping. Any conformity assessment requires the applicable standards and a separate formal process.

| Reference | Use in this framework |
|---|---|
| ISO/IEC 42001 | AIMS structure and audit mapping |
| ISO/IEC 23894, 42005 | Risk and impact assessment |
| ISO/IEC 5338, 12207, 15288 | AI, software and system lifecycles |
| ISO/IEC 27001, 27701 | Security, privacy and supplier controls |
| NIST AI RMF and Generative AI Profile | Risk management activities and generative AI risks |
| WHO, IMDRF and FUTURE-AI | Healthcare ethics, regulation, clinical evidence and deployment |

## 8. A minimum implementation plan

- **By day 30**, establish the inventory, G0/G1 screening, hard stops, owners and restrictions on unapproved tools.
- **By day 60**, use charters, requirements and validation plans. Establish essential logging and a tested fallback.
- **By day 90**, aim to walk a purchased application and an integrated application through G0–G8. Prepare a release dossier and management review for each. Readiness governs any decision to go live.

## 9. Research scope and limitations

The contribution is a traceable design that others can implement and evaluate. The supplied tests cover synthetic routing and action checks. They cannot establish patient benefit, fewer incidents or third-party certification. The [evaluation protocol](evaluation.md) proposes measures of reviewer agreement, control coverage, event detection and workload.
