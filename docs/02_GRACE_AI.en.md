# GRACE-AI

[繁體中文](02_GRACE_AI.md) · [English home](../README.md) · [Bilingual index](../LANGUAGES.md) · [Review rules](catalog.en.md)

*Governance, Risk and Autonomy Control for Healthcare AI*

## Executive summary

GRACE-AI determines the purpose, accountable parties, acceptable risk and permissible autonomy of an application. It specifies when to narrow its use, suspend it, reconsider a decision or retire it. Engineering and runtime teams use these conditions in their own checks.

## 1. Governance structure

Identify the people responsible for the process, clinical safety where relevant, IT and security, data and privacy, independent validation, and final risk acceptance. Process and clinical leads define intended uses and tolerable failures. Technical and data leads specify controls. An independent reviewer challenges the evidence. The final decision maker records any remaining risk they accept.

In small hospitals one person may hold several roles. Preserve different professional judgments. When the same person proposes, develops and evaluates a system, arrange second-line or external review. A party with an interest in the outcome cannot unilaterally clear conflicts, clinical safety, independent validation and final acceptance.

## 2. Six dimensions of governance

Describe a concrete scenario. Will the output enter the official record, change priority of care or require a manual alternative? Who can override it? How quickly can an error be detected? Each dimension calls for a separate answer.

| Dimension | Review question |
|---|---|
| G · Governance readiness | Are there an inventory, assigned owners, procedures, management review and an exit path? |
| R · Risk and impact | What are the consequences for patients, staff, rights, security, equity and operations? |
| A · Autonomy and action | Can the system read, draft, write, notify or trigger a workflow? |
| C · Confidence calibration | Can users interpret sources, uncertainty, limitations and escalation criteria? |
| E · Evidence | What supports this claim for the proposed purpose, population, site and version? |
| T · Traceable accountability | How are incidents, suspension, corrective action, changes and review managed? |

## 3. Risk and autonomy

These are separate scales. A clinical draft may require complete physician review. An administrative tool may send messages or change records without review. The former can carry substantial risk with limited autonomy. The latter may require strong action controls.

### 3.1 Risk R0–R5

Assess the greatest plausible harm from error or misuse for each use and workflow. Consider severity, likelihood, detectability, affected population and reversibility. The same model can warrant different levels in different departments.

| Level | Scope |
|---|---|
| R0 | Inventory entry |
| R1 | Low-risk administration |
| R2 | Knowledge and workflow support |
| R3 | Drafts using patient data or moderate clinical assistance |
| R4 | High-impact decision support |
| R5 | Automated clinical intervention or unacceptable risk |

### 3.2 Autonomy A0–A5

Inspect what tools and interfaces can actually do. Stronger capabilities require stricter permissions, review, logging and recovery.

| Level | Capability |
|---|---|
| A0 | Answer only |
| A1 | Query approved knowledge |
| A2 | Read internal data without writing |
| A3 | Draft for use after human review |
| A4 | Trigger a controlled workflow |
| A5 | Automatically perform a high-impact write or intervention |

As risk rises, reduce autonomy and require stronger local evidence and oversight. The framework prohibits R5 and A5 by default. Any exceptional pathway would require explicit regulatory grounds, approval by the competent authority and the highest assurance level. The public software stops both categories without exception.

## 4. Hard stops

Any single condition below stops progression. A high score elsewhere cannot override it. Reviewers may narrow scope, require sandbox use, reduce autonomy, request validation or add a manual step. Corrective evidence must be reassessed before any permission is restored.

| ID | Stop when this condition holds |
|---|---|
| HS-01 | Unclear purpose, exclusions, accountable owner or affected population. |
| HS-02 | Unresolved legal basis, sensitivity or flow of data. |
| HS-03 | Undetermined device, research or regulatory pathway. |
| HS-04 | High-impact output or action lacks an identified human reviewer, logs or a chain of accountability. |
| HS-05 | Insufficient competence, independent validation or authorization, or unmanaged conflicts in a high-risk review. |
| HS-06 | No way to stop, recover or switch to a manual process. |
| HS-07 | Opaque supplier, model, version, data flow or update process, or unpinned data or model versions. |
| HS-08 | Local evidence below PRISM E2 for proposed contact with real patients or workflows in a pilot, operational use or expansion. |
| HS-09 | Unresolved material risk to patient safety, security or privacy. |
| HS-10 | Requested autonomy exceeds the lowest applicable ceiling. |
| HS-11 | Unmet applicable Ministry of Health and Welfare requirements for transparency, disclosure or responsible AI. |

## 5. How governance limits autonomy

Apply the lowest of the ten ceilings. A highly accurate model may still need read-only operation if recovery is weak. A trained supervisor can help a user act within a limited scope. A team can gather evidence at A2 or A3 and request a separate decision before moving to A4.

| Input | Constraint |
|---|---|
| legal | Laws and competent authorities |
| governance | Organizational governance maturity |
| care | Competence and role authorization |
| forge | Engineering and lifecycle readiness |
| prism | Maturity of available evidence |
| vital | Runtime controls |
| clinical | Clinical accountability and human oversight |
| continuity | Operational continuity and recovery |
| corrigibility | Measured ability to accept correction |
| risk | Limits for the assigned risk level |

## 6. Decision record

Use the [decision template](../templates/DECISION_RECORD.md) to tell the project lead what to deliver, administrators which permissions to set, users what they may do and auditors how the decision was reached. Retain at least the following.

- Authorized and prohibited uses, users, setting and data.
- Risk, requested autonomy and maximum permitted autonomy.
- CARE roles, qualifications and substitutes.
- PRISM evidence versions and limitations.
- FORGE release baseline and triggers for reassessment.
- VITAL tools, permissions, human review, logs, suspension and recovery.
- Effective period, monitoring, review and retirement criteria.
- Dissenting views, conflicts and reasons for accepting remaining risk.

Reference the prior decision when assessing changes. A minor interface adjustment may qualify for a shorter review. Revisit the relevant gates for changes to purpose, data, model, supplier, autonomy or population.

## 7. Governance maturity

Assess whether the organization can repeat a safe decision and act on new evidence. Project volume alone tells little about readiness. An organization that cannot respond to an incident or restore service should limit autonomy, even with a skilled development team.

| Level | Demonstrated capability |
|---|---|
| L0 | No established governance |
| L1 | Inventory and named owners |
| L2 | Applicability and evidence review |
| L3 | Controlled pilots |
| L4 | Routine operations, monitoring, corrective action and management review |
| L5 | Cross-project learning and ongoing assurance |

## 8. Hospital profile

The proposer answers a short factual screen. Specialists classify risk and autonomy, check hard stops and assess six domains. The decision summary records admission, restrictions or suspension. Frontline users follow tool cards, procedures, system prompts and escalation paths. They need no independent assessment of organizational maturity.

## 9. Minimum evidence

Retain the inventory, meeting and decision records, conflicts, exceptions, risk acceptance, monitoring, incidents, management review, CAPA, reassessments and retirement records. A later reviewer should be able to reconstruct the decision, its date, evidence and owner, what risk remained and what would reopen it. Link monitoring and incidents back to the decision.

### RC9 implementation notes

Separate archival format checks from decision consistency and live enforcement. A review route grants no authority. [Checks](../profiles/agentic-ai/profile.en.md)
