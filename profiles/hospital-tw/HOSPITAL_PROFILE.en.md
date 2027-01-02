# AICF Nexus Hospital Profile

[繁體中文](HOSPITAL_PROFILE.md) · [English home](../../README.md) · [Bilingual index](../../LANGUAGES.md)

## Operating guidance for hospitals in Taiwan

**Version 1.0.0-rc.9** · Research implementation profile

Staff should be able to act safely using instructions they can understand, steps they can perform and decisions the system can trace.

## 1. Purpose

This profile applies the six domains to local hospital roles and routines. It preserves the core framework while presenting only the checks, actions and escalation conditions each role needs.

- Preserve regulatory, risk, engineering, competence, evidence and runtime controls.
- Keep the instructions specific to the user’s task.
- Escalate uncertainty so frontline staff need not settle legal or modeling questions.
- Enforce rules through permissions, input fields, workflow and logs where possible.
- Retain the responsible person, version, evidence and time for each decision.

## 2. Turning a requirement into practice

| Stage | Content | Example |
|---|---|---|
| Requirement | Law, standard, contract or local policy | Keep personal information out of unapproved external tools. |
| Decision | Risk, autonomy, responsibility and exceptions | Only controlled internal tools, R3/A3 in this example. |
| Control | Organizational or technical safeguard | Masking, named reviewer and suspension. |
| Procedure or system rule | What people and software do | SOP, five questions, tool card and access permissions. |
| Evidence | What demonstrates operation | Logs, overrides, assessments, incidents and review. |

## 3. Essentials for frontline staff

### 3.1 Five questions

1. Has the hospital approved this tool?
2. May I enter these data?
3. Am I qualified and authorized for this function?
4. Has the appropriate person checked the AI output?
5. If an error, disclosure or anomaly occurs, have I stopped the affected activity, preserved evidence, switched to manual operation and reported it?

**If any answer is uncertain, stop and escalate under the relevant procedure.**

[Open the five-question card](job-aids/AI_USE_FIVE_QUESTIONS.en.md)

### 3.2 Tool card

Display scope and exclusions, personnel and qualifications, permitted and prohibited inputs, nature of output, review duties, prohibited automatic actions, exception and fallback procedures, responsible unit, version and review date at the point of access. Use the [blank tool card](job-aids/AI_TOOL_USE_CARD_TEMPLATE.en.md).

### 3.3 Initial screen

Proposers answer [12 questions](../../docs/catalog.en.md). Flag patient data, decisions affecting care, writes, notifications, device status, research, external services, lack of fallback or unclear ownership. Apply the relevant stop or specialist review rule.

## 4. Division of responsibility

| Role | Must understand | Leave to the appropriate specialist |
|---|---|---|
| General user | Approval, data restrictions, review and reporting | Legal effect, model architecture and aggregate risk |
| Manager or proposer | Purpose, workflow, value, users and fallback | Detailed security testing and statistical validation |
| Clinical safety lead | Patient risks, supervision, failure modes and disclosure | Software supply chain details |
| IT and security | Architecture, permissions, logs, vendors, shutdown and recovery | Clinical benefit |
| Validator | Design, statistics, human factors, equity and limitations | Final risk acceptance |
| Governance committee | Decisions, limits, expiry and exceptions | Execution of individual engineering tasks |

## 5. Competence and authorization

CARE uses roles, evidence, observable work and limits on delegation. Tier 1 covers safe use, data boundaries and reporting. Tier 2 covers checking, revising and rejecting output within an assigned workflow. Tier 3 assigns specialist responsibility for clinical work, governance, engineering, data, security, procurement or evidence. Bind every qualification to a tool, context, data, version and validity period.

## 6. Operating procedures

[Frontline cards and control packages](cards.en.md) have separate identifiers.

| Procedure | Task | Trigger |
|---|---|---|
| [SOP-01](sops/SOP-01.en.md) | Checking tool approval and requesting access | A new or external tool is proposed, or approval is uncertain. |
| [SOP-02](sops/SOP-02.en.md) | Data entry and de-identification | Input may include personal information, health records, images, audio, credentials or confidential information. |
| [SOP-03](sops/SOP-03.en.md) | Reviewing an AI output for official use | An output could enter a record, document, decision, notice or report. |
| [SOP-04](sops/SOP-04.en.md) | High-impact clinical actions and external notices | The task concerns diagnosis, orders, prescriptions, official records, patient notices, transfer or claims. |
| [SOP-05](sops/SOP-05.en.md) | Reporting errors, disclosures and incidents | A fabricated result, excess privilege, disclosure, outage, drift or another anomaly occurs. |
| [SOP-06](sops/SOP-06.en.md) | Starting an AI project at G0–G2 | A proposal, budget, request for pricing, purchase or formal kickoff is being considered. |
| [SOP-07](sops/SOP-07.en.md) | Changes to models, prompts, retrieval, skills or suppliers | A change could affect purpose, results, data, permissions, performance or responsibility. |
| [SOP-08](sops/SOP-08.en.md) | Qualifications, authorization, role changes and renewal | Onboarding, transfer, substitution, expiry, a major incident, suspension or reinstatement occurs. |

## 7. Two stages of review

1. The initial screen identifies when to stop, escalate or continue to a specialist assessment.
2. Governance, clinical, IT, competency, engineering and evidence leads complete the six-domain assessment and decision record.

Vetoes take priority. Domain scores locate gaps and are never summed.

## 8. Introduction and audit

### 8.1 Ninety-day plan

- **Days 0–30** cover inventory, the five questions, tool cards, SOP-01, SOP-02, SOP-05 and hard stops.
- **Days 31–60** cover screening, G0–G2, roles, access and manual alternatives.
- **Days 61–90** cover specialist assessments, release dossiers, monitoring, incident exercises and management review.

### 8.2 Minimum audit evidence

Keep the inventory, tool card versions, requests and decisions, competence and authorization, validation, overrides, logs, incidents, shutdown and recovery exercises, changes, reviews and retirement records.

## 9. Traceability to the core

| Artifact | ALIGN | GRACE | CARE | FORGE | PRISM | VITAL |
|---|---|---|---|---|---|---|
| Five questions and tool card | ● | ● | ● | | | ● |
| Initial screen and hard stops | ● | ● | | ● | | |
| Charter and gates | ● | ● | ● | ● | ● | ● |
| Validation and monitoring | | ● | | ● | ● | ● |
| Permissions, logs and shutdown | | ● | ● | ● | | ● |
| Decision record | ● | ● | ● | ● | ● | ● |

## Related reviews

[Data pathways](data.en.md) · [Agentic profile](../agentic-ai/profile.en.md)
