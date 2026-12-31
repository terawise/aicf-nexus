# Review fields and decision rules

[繁體中文](catalog.md) · [English home](../README.md) · [Bilingual index](../LANGUAGES.md)

The [rule definitions](../aicf_reference/catalog.json) govern both languages. The [English labels](labels.en.json) use the same IDs. Use JSON booleans for the screen. Explicit `null` requests expert review. An omitted answer is incomplete.

## 12 screening questions

| ID | Question | Routine answer | If the opposite is declared |
|---|---|---|---|
| Q1 | Is the tool on the hospital’s approved inventory? | true | STOP |
| Q2 | Are intended uses, exclusions and the accountable owner clear? | true | STOP |
| Q3 | Have the data source, legal basis, sensitivity and flow been confirmed? | true | EXPERT_REVIEW |
| Q4 | Does this involve patient data or a clinical workflow? | false | EXPERT_REVIEW |
| Q5 | Could it affect diagnosis, priority of care or an official record? | false | EXPERT_REVIEW |
| Q6 | Can it write, notify, initiate a workflow or take action as an agent? | false | EXPERT_REVIEW |
| Q7 | Has the applicable device or SaMD status and research or IRB pathway been determined? | true | STOP |
| Q8 | Does it involve an external cloud service, third-party API or supplier? | false | EXPERT_REVIEW |
| Q9 | Are the operational, clinical (where applicable), IT and security owners identified? | true | STOP |
| Q10 | Is an identified person responsible for reviewing high-impact outputs? | true | STOP |
| Q11 | Are shutdown, recovery and manual procedures available? | true | STOP |
| Q12 | Are local validation, monitoring, incident response and reassessment planned? | true | EXPERT_REVIEW |

## 11 hard stops

Enter `CLEAR` or `STOP` for each item. Unassessed, blank or missing fields cannot pass. This demonstration accepts no waiver.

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

## 24 controls across six domains

Score each control from 0 to 4. The levels are 0 for no evidence, 1 for initial work, 2 for partial implementation, 3 for effective operation and 4 for continuous auditability. Supply an evidence reference for every domain. Apply hard stops first, then use the lowest domain mean for [routing](evaluation.md).

| ID | Item to assess |
|---|---|
| AL-01 | Applicable laws, guidance, contracts and standards are identified. |
| AL-02 | Each obligation is linked to an owner, control and evidence. |
| AL-03 | Versions of laws and standards and verification dates are traceable. |
| AL-04 | Exceptions and legal or regulatory advice are recorded. |
| GR-01 | Purpose, exclusions, responsibility and risk acceptance are clear. |
| GR-02 | Evidence supports the risk and autonomy ratings, hard stops and restrictions. |
| GR-03 | The decision includes scope, expiry, monitoring and suspension. |
| GR-04 | Management review, incidents, corrective and preventive action and retirement processes work. |
| CA-01 | Required roles have evidence of competence for the relevant setting. |
| CA-02 | Permissions are tied to tools, data, version and expiry. |
| CA-03 | High-risk assessments include work samples or direct observation. |
| CA-04 | Delegation, expiry, suspension and renewal processes work. |
| FO-01 | G0–G2 are complete before procurement or formal kickoff. |
| FO-02 | Requirements, data, architecture, suppliers and secure development are controlled. |
| FO-03 | Model, prompt, retrieval, skill and tool versions are traceable. |
| FO-04 | The dossier and procedures for change, rollback and retirement are complete. |
| PR-01 | Assurance claims and the intended use can be measured. |
| PR-02 | Local validation covers performance, robustness, fairness and human factors. |
| PR-03 | Controlled pilots and monitoring support the current use. |
| PR-04 | Triggers for drift response, incident action and revalidation are clear. |
| VI-01 | Tools are explicitly allowed and restricted by least privilege and effect level. |
| VI-02 | Human review, abstention, handoff, shutdown and recovery can be enforced. |
| VI-03 | Logs bind each action to its source, version, decision and operator. |
| VI-04 | Teams have rehearsed monitoring, blocking on failure and manual fallback. |

## Lifecycle

| Gate | Activity |
|---|---|
| G0 | Concept and proposal |
| G1 | Preliminary screening |
| G2 | Kickoff and project charter |
| G3 | Requirements and risk |
| G4 | Data and knowledge |
| G5 | Architecture and procurement |
| G6 | Development and training |
| G7 | Validation and pilot |
| G8 | Release and deployment |
| G9 | Operational monitoring |
| G10 | Change and revalidation |
| G11 | Retirement and archiving |
