# ALIGN-AI

[繁體中文](01_ALIGN_AI.md) · [English home](../README.md) · [Bilingual index](../LANGUAGES.md) · [Review rules](catalog.en.md)

*Regulatory, Standards and Assurance Alignment for Healthcare AI*

## Executive summary

A statute, an agency guideline, a grant condition and a voluntary standard may address the same application with different legal effects. ALIGN-AI identifies which requirements apply and connects each to a decision, control, owner and item of evidence.

## 1. Scope, inputs and outputs

Start with the application profile, intended use, data flows, deployment location and model, users, patient interaction, suppliers and possible device or research status. Identify triggers and assign unresolved questions to the relevant legal, privacy, medical device, research or contracting specialist.

Produce a requirements register, applicability decisions, regulatory limits, control mappings, evidence requirements and update notices. For each obligation, indicate when it applies, who owns it, how to test it and when to reassess it. Legal advice, regulatory determinations, market authorization, ethics review and certification remain separate professional processes.

## 2. Six types of authority

Identify the legal effect and scope of each source before resolving conflicts. Prefer controls that protect people, data and the organization within those obligations. For new uses with unclear rules, record uncertainty, advice received and interim limits. Silence alone cannot establish permission.

| Source | Examples in the Taiwan profile | How to handle it |
|---|---|---|
| Laws and regulations | Personal data, medical care, medical devices, human subjects research and electronic records | Give binding provisions priority wherever applicable. |
| National AI policy and risk frameworks | Taiwan’s AI basic law and the digital ministry’s AI risk classification framework | Establish the legal status and responsible authority for each instrument. |
| Health administration guidance | Ministry of Health and Welfare guidance on generative and responsible AI | Translate applicable guidance into local controls and recommended practice. |
| Contracts, grants and assessments | Healthy Taiwan initiatives, procurement terms, NHQA and HIMSS | Check the particular agreement or program. |
| International standards | ISO/IEC 42001, 23894, 42005, 5338, 27001 and 27701 | Record voluntary adoption, contractual use or certification scope. Claim only certifications held. |
| Research and industry frameworks | WHO, IMDRF, FUTURE-AI, NIST AI RMF and CHAI | Use as design, evidence and comparison resources. |

## 3. Applicability in Taiwan

The same language model may draft public education material, summarize administrative information or support clinical decisions. Each workflow raises different questions about data, professional responsibility, disclosure and device classification.

Use two stages. Ask the proposer about observable facts and then obtain a documented determination from qualified reviewers for high-impact, cross-border, research or device questions.

1. Does the application process personal data, records, images, audio or other sensitive information?
2. Could it affect diagnosis, treatment, care priority, official records, patient notices or claims?
3. Could it qualify as a medical device or SaMD?
4. Does it involve research, human subjects, secondary use or a determination by an institutional review board (IRB)?
5. Does it use external cloud services, international transfers, third-party models or vendors?
6. Does it interact directly with patients or the public?
7. Can it write, notify, trigger workflows or act autonomously?
8. Do grants, institutional policies, agreements or assessment criteria impose conditions?

Mark unanswered questions as pending, including during a trial.

## 4. Requirements register

Summarize each requirement in your own words and link it to affected applications and procedures. A testable privacy rule identifies the data that must stay in an approved environment, roles with access, enforcement point, logs and exception process. A change to the source should reveal which controls need review.

| Field | What to record |
|---|---|
| Requirement ID | Unique identifier |
| Source and effect | Document, version, authority and binding effect |
| Applicability trigger | Conditions that activate the requirement |
| Requirement statement | A concise paraphrase that respects rights in protected text |
| Owner | Responsible legal, data, clinical, IT or procurement role |
| Control mapping | Relevant GRACE, CARE, FORGE, PRISM and VITAL controls |
| Evidence | Decision, document, test or log to retain |
| Review date | Last verification and reassessment schedule |

## 5. Using ISO/IEC 42001

Map organization-wide AIMS responsibilities into ordinary project records so evidence is available for management review. A formal gap assessment still requires a licensed current edition, defined scope, applicable criteria and an appropriate assessment process. This mapping alone cannot establish conformity.

| Management topic | AICF Nexus contribution |
|---|---|
| Context and scope | Core, application profile and requirements register |
| Leadership and roles | GRACE and CARE |
| Planning, risk and impact | GRACE, ALIGN and PRISM |
| Support, competence and documentation | CARE and shared evidence |
| Operations, lifecycle and suppliers | FORGE and VITAL |
| Performance evaluation | PRISM and GRACE management review |
| Improvement | Incidents, CAPA, change, revalidation and retirement |

## 6. International reference families

Select each reference according to the question. Record whether it informs design, specifies a contract, guides an internal audit or defines certification scope.

- **Management and governance** draw on ISO/IEC 42001 and 38507.
- **Risk and impact** draw on ISO/IEC 23894 and 42005, and ISO 14971.
- **Engineering and lifecycle** draw on ISO/IEC 5338, 12207 and 15288, IEC 62304 and IEC 81001-5-1.
- **Security and privacy** draw on ISO/IEC 27001, 27701, 29134 and 27036.
- **Data and quality** draw on ISO/IEC 25059, the 5259 series, 24027, 24028 and 24029-1.
- **Medical AI and evaluation** may use WHO, IMDRF, FUTURE-AI, DECIDE-AI, CONSORT-AI, SPIRIT-AI, TRIPOD+AI, STARD-AI, CLAIM and PROBAST+AI.

## 7. From an obligation to a working control

Consider a requirement for an identified professional to review high-impact outputs. GRACE records the restriction and accepts or rejects the risk. CARE specifies qualifications. FORGE incorporates review in the charter, procurement terms, requirements and user interface. PRISM tests whether review works. VITAL blocks an unapproved write and logs the outcome. The hospital profile converts those decisions into operating procedures, tool cards, the five questions and review checklists.

Engage the relevant specialists at G0–G3. Reopen the assessment after material changes, incidents or changes to external requirements.

## 8. Minimum evidence

Keep case facts, source and version, verification date, applicability decision and reasons, consultations, responsible parties, exceptions, control mappings, contract terms and audit or management reviews. Explain exclusions so the next reviewer knows whether changed facts invalidate them.

## 9. Limitations

Rules and interpretations vary by date, jurisdiction and facts. For high-risk or ambiguous cases, seek qualified legal, device, research ethics or regulatory advice and record interim restrictions. Verify sources and editions before operational use. This chapter supports governance mapping and supplies no case-specific legal determination.

## Scope of agentic systems

Taiwan’s Ministry of Health and Welfare states that its [guidance on generative AI in healthcare institutions](https://dep.mohw.gov.tw/DOMA/cp-2708-87421-106.html), issued on 29 May 2026, did not include AI agents in its scope. Assess content generation, tool use and external actions separately. The controls for agents in this project are independent research proposals without regulatory endorsement.

### RC9 implementation notes

Record source revision, jurisdiction, effective dates, trigger, owner and case evidence. Keep unassessed rows open. [Checks](../profiles/hospital-tw/data.en.md)
