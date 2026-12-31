# Frontline cards and control packages

[繁體中文](cards.md) · [English home](../../README.md) · [Bilingual index](../../LANGUAGES.md) · [Hospital profile](HOSPITAL_PROFILE.en.md)

Cards H-01 through H-08 have a separate numbering system from procedures SOP-01 through SOP-08. The suffix alone does not determine the corresponding procedure. For a monitoring incident under H-06, use [SOP-05](sops/SOP-05.en.md).

| ID | Card | When | What to do | Record |
|---|---|---|---|---|
| H-01 | Five questions and purpose | Before using an approved tool | Confirm purpose, user, data, review and stopping. Stop and escalate any uncertainty. | User, tool, version, purpose, time and escalation |
| H-02 | Minimum necessary data | Before entering patient, staff or sensitive data | Use only approved fields and necessary data. Keep data out of unapproved models and services. | Category, authority, purpose, minimization check and destination |
| H-03 | Human review | Before an output affects records, orders, care, notices or other consequential work | Obtain review by an authorized person before the output takes effect. | Reviewer, result, changes, overrides and time |
| H-04 | High-impact action | Before R3+, S3+ or A3+ actions | Recheck the patient or target, action, effects, reversibility and approved scope. Reject actions outside the scope. | Request, policy decision, human approval and outcome |
| H-05 | Shutdown and recovery | Error, incident, drift, supplier problem or breach of scope | Stop the affected capability. Switch to manual work or a stable version. Report the event. | Shutdown, rollback, incident and recovery time |
| H-06 | Monitoring and escalation | Low confidence, anomaly, repeated failure, alert or threshold breach | Maintain restrictions. Escalate to the designated role at the specified threshold. Restrict or suspend if needed. | Measure, threshold, alert, escalation and response |
| H-07 | Version and change | Model, prompt, retrieval, skill, tool, data or supplier change | Check scope. Block a release outside it and request G10 reassessment. | Change record, version or digest, impact and revalidation |
| H-08 | Role and access | Sign-in, shift change, delegation, reassignment or expiry | Verify current CARE qualifications and access rights. Deny or restrict mismatches. | Identity, role, qualification, tool and data permissions, expiry |

## Delivering each requirement

| ID | Requirement | Rule | Control | Artifact | Owner | Evidence |
|---|---|---|---|---|---|---|
| CP-01 | No internal data in unapproved tools | Stop if unlisted | Inventory and approval | Five questions, H-01, approved list | IT and governance | Inventory and permission logs |
| CP-02 | Keep records and personal data in approved environments | Apply data classification | Masking and minimization | H-02 and input restrictions | Data and privacy | Data flow and access logs |
| CP-03 | Human accountability for consequential results | Identify A3/A4 reviewer | Draft labels and approval | H-03, H-04 and confirmation | Clinical and operational | Overrides and sign-off |
| CP-04 | Name owners for every application | Stop if unclear | Responsibility matrix and deputies | Charter | Governance and project | Charter and decision |
| CP-05 | Control model and supplier changes | Revalidate significant changes | Versions, inventory and change review | H-07 and change record | FORGE | Versions and tests |
| CP-06 | Evidence must fit local use | Limit to sandbox or pilot as allowed by hard stops | PRISM claims and evidence levels | Validation plan, monitoring and H-06 | Validators | Evidence package |
| CP-07 | Align competence and access | Restrict insufficient qualifications | Role and expiry checks | H-08 and identity rules | CARE and IT | Authorization and access logs |
| CP-08 | Stop and use manual alternatives on failure | Block execution on uncertainty | Shutdown, recovery and continuity plan | H-05 and stop switch | IT and users | Incidents and exercises |
