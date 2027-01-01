# CARE-AI

[繁體中文](03_CARE_AI.md) · [English home](../README.md) · [Bilingual index](../LANGUAGES.md) · [Review rules](catalog.en.md)

*Clinical AI Roles, Competency and Authorization Framework*

## Executive summary

CARE-AI describes roles, observable work, assessment evidence, supervision, the scope and duration of each permission, and how to withdraw it. External qualifications, course hours and local training tiers can support an assessment. High-risk work requires a separate grant of authority. The three-tier model belongs to the hospital profile so the core can apply across professions, institutions and deployment models.

## 1. Scope

**Education** records learning. **Competence** means performing a task correctly in context. **Authorization** is a formal decision by the organization after considering competence, tool risk and supervision. Completing a generative AI course alone cannot permit a clinician to create and sign medical records with a particular tool or an engineer to approve their own high-risk model.

CARE covers roles, competence, assessment, supervision, delegation, authorization, renewal, restriction and revocation. Education teams administer courses. FORGE manages engineering, PRISM evaluates performance and VITAL enforces runtime restrictions.

## 2. Role catalog

Define each role by its inputs, outputs, decision rights, required skills and incompatible duties. A platform operator may lack authority to validate clinical quality or accept residual risk. Connect roles to the task, tool, data, setting, risk, autonomy and supervision. Identify who takes over approvals, permissions and monitoring when an employee or supplier changes roles or leaves.

| Family | Examples |
|---|---|
| Use | General, clinical and administrative users, departmental champions |
| Govern | Proposers, clinical safety, privacy, security, compliance, committee members and decision makers |
| Build and operate | Product, software, data, machine learning, MLOps, platform, supplier and operations staff |
| Validate | Methods, statistics, clinical assessment, human factors, fairness and independent testing |

## 3. Seven competency domains

1. AI, data literacy and uncertainty.
2. Safety, ethics, privacy and responsible use.
3. Clinical or operational workflow, patient safety and human factors.
4. Evidence appraisal, statistics, bias and fairness.
5. Governance, law, procurement and accountability.
6. Systems, data, models, agents, security and lifecycle engineering.
7. Communication, leadership, learning from incidents and continuous improvement.

Set observable expectations for each role. A user should recognize a population outside the intended scope. A validator should design subgroup analyses, interpret uncertainty and propose monitoring thresholds. Engineers need to manage the data, model, agents, security and delivery lifecycle.

## 4. Activities that can be entrusted to a person

For each activity, define acceptable performance, critical failures, supervision and the amount of evidence required. For patient safety, official writes or a high degree of autonomy, use repeated observations in context. Assess whether a person can perform these tasks.

- Stay within an approved purpose and recognize prohibited situations.
- Check sources, required data, uncertainty and outputs.
- Accept, change or reject a suggestion and document overrides.
- Protect data and recognize prompt injection and unauthorized AI use.
- Report an incident and activate the manual fallback.
- Define the use, workflow, expected benefit and exclusions.
- Assess risk and impact and recommend an autonomy limit.
- Interpret validation results and local limitations.
- Review disclosure, fairness, device, research and contract issues.
- Design runtime controls, monitoring, recovery and change procedures.
- Lead decisions about admission, risk acceptance, restriction and retirement.

## 5. Proficiency and supervision

Rate each activity separately. A physician may demonstrate L3 for reviewing summaries and L1 for interpreting model fairness. Years in a role cannot establish either rating.

| Level | Degree of responsibility | Typical evidence |
|---|---|---|
| L1 · Explain | Describe principles under close supervision | Knowledge checks and discussions |
| L2 · Follow a procedure | Carry out routine steps with individual review of results | Simulations, work samples and direct observation |
| L3 · Work independently within scope | Handle common variations, recognize when to escalate and take responsibility | Repeated observations and supervisor and assessor sign-off |
| L4 · Lead and delegate | Design processes, supervise others, manage exceptions and improve practice | Project, committee, audit and incident records |

## 6. Assessment principles

Use multiple evidence sources. A knowledge test checks concepts, a simulation shows judgment, and work samples, logs and incident reviews show actual behavior under pressure.

- Course completion, attendance and certificates alone are insufficient.
- Assess high-risk roles through simulations, work samples, direct observation or independent evaluation.
- Treat a critical safety failure separately from average performance.
- Qualify assessors, disclose conflicts and specify thresholds, appeals, validity and reassessment triggers.
- Update evidence when tools, workflows, versions, regulations or incidents change the task. An unexpired credential may still require reassessment.

## 7. Competency and authorization record

Link each person and role to competencies, activities and proficiency level, supporting evidence, assessor, authorized tools and versions, contexts, data, maximum risk and autonomy, supervision, validity period, limits, substitutes, suspension and renewal triggers.

Connect this record to identity and access management, approved tools and duty rosters. When a role changes, authority is suspended or a qualification expires, restrict the affected functions and notify their owner.

## 8. Authorization rules

Grant the minimum access for each task. Querying, drafting, approval and writing can carry separate permissions. High-risk work may require two roles or a shorter period of validity.

- Require competence, an approved tool, matching role and current decision record.
- Include reviewers independent of the developer for high-risk work.
- Restrict or reassess on a changed role, expiry, significant release, incident, violation or workflow change.
- Tie access to data, functions, approvals and writes to active authorization.
- Restore access only after the necessary investigation, training, reassessment and risk review.

## 9. Three tiers in the hospital profile

Tier 1 covers safe use and boundaries. Tier 2 covers accountable work in a specific context. Tier 3 identifies professional responsibility with additional distinctions for clinical work, governance, engineering, data, security, procurement or evidence. Two Tier 3 users can hold different permissions. Keep detailed role, activity, tool and evidence records behind this simple interface.

## 10. Suppliers and contractors

Require named roles, evidence of competence and comparable experience, secure software development and MLOps practices, incident support and a process for staffing changes. Set expectations for data, code or configuration, testing, updates and exit. Keep internal reviewers who can understand, challenge and approve supplier work. The hospital retains responsibility for data, permissions, validation, suspension and acceptance of risk.

## 11. Measures

Track role coverage, differences between actual and approved permissions, expired competence, critical failures, override quality, incident learning, substitute coverage and performance after training. Link educational activity to evidence of improved work.

### RC9 implementation notes

Verify responder qualifications at handoff. Keep an unanswered request open and escalate at the deadline. [Checks](../profiles/agentic-ai/profile.en.md)
