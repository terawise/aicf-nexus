# PRISM-AI

[繁體中文](05_PRISM_AI.md) · [English home](../README.md) · [Bilingual index](../LANGUAGES.md) · [Review rules](catalog.en.md)

*Evidence, Validation and Continuous Monitoring for Healthcare AI*

## Executive summary

PRISM-AI defines claims, evidence levels, validation, pilots, monitoring, drift detection, incident review and revalidation. Evaluation includes the model, data, workflow, human factors, users, procedures, access and fallback. Technical performance alone cannot demonstrate clinical benefit.

## 1. Five dimensions of evidence

1. Technical performance and calibration.
2. Clinical or operational validity, usefulness and local applicability.
3. Fairness, robustness, failure modes and safety.
4. Human factors, workflow, overrides, adoption and workload.
5. Operations, security, cost, drift and continuity.

An accurate system can still fail a critical subgroup, invite overreliance, respond too late or change versions without adequate monitoring. Measure each dimension separately.

## 2. Evidence maturity E0–E5

The level describes what the available evidence can currently support. Match it to the intended use, risk, autonomy and setting. A low-risk administrative application may require less evidence than a high-impact clinical use. The volume of published research cannot establish local suitability.

| Level | Evidence available |
|---|---|
| E0 | Claims, demonstrations or vendor material only |
| E1 | Technical feasibility and basic testing |
| E2 | Retrospective validation at the local institution |
| E3 | A controlled prospective pilot or shadow operation |
| E4 | Evidence of clinical or operational impact with formal monitoring |
| E5 | Ongoing assurance across contexts and revalidation across versions and sites |

E1 supports technical exploration. E2 supports limited local evaluation. E3 concerns a controlled prospective pilot. Routine use and claims of benefit generally call for E4 or above. Evidence informs the lifecycle gate and autonomy ceiling. It cannot authorize a deployment by itself.

## 3. Assurance claim

Write a measurable statement with conditions that could disprove it. For example, a specific release should identify high-risk cases with a prespecified sensitivity in an adult inpatient unit, given defined data completeness and physician review. Another example tests whether the summary error rate stays below a threshold without increasing mean work time in a specified outpatient workflow.

Link each claim to the owner, assumptions, data, methods, results, contrary evidence, limitations and conditions for revalidation. Evidence from other sites, populations or versions warrants a narrower claim.

## 4. Minimum validation package

- Intended and excluded uses, thresholds and criteria for acceptance.
- Representative data, population description and how training and evaluation sets were separated.
- Baseline comparisons, errors, uncertainty, calibration, subgroup performance, fairness and robustness.
- Missing or conflicting information, prompt injection, unauthorized actions and failures.
- Human factors, overrides, overreliance, rejection, workflow and workload.
- Privacy, security, interruptions, recovery and manual alternatives.
- Version, reproducibility, limitations and sign-off.

Include the failure patterns hidden by averages, how a person can detect and correct them, and the situations that require refusal or escalation. For generative and agentic tasks, test sources, fabricated statements, tool misuse, extended tasks and irreversible effects.

## 5. Evidence by system type

Start with intended use and the consequences of failure. A generic benchmark cannot replace testing under relevant local conditions.

| System | What to examine |
|---|---|
| Generative | Factuality, completeness, citations, abstention, information exposure, consistency and reproducibility |
| Retrieval-augmented | Evaluate retrieval quality and generation separately. |
| Predictive | Discrimination, calibration, external validity, population shift, decision curves and error costs |
| Imaging | Image quality, equipment and population differences, reading workflow and human interaction |
| Agentic | Planning, tool selection, effects of each tool, state, traces, loops, unauthorized actions, resource use and stopping |
| Administrative | Correctness, sensitive information, process deviations, burden and operational impact |

## 6. Continuous monitoring

Tie every indicator to a claim and risk. Monitor input drift, missing data, performance, overrides, adoption, abstentions, incidents, security, latency, availability, cost, workload, differences between groups and supplier updates.

Name an owner, review interval and thresholds. For each threshold specify the response, from observation or warning to restriction, suspension, revalidation or management review. A dashboard needs an accountable response process.

## 7. Revalidation triggers

Reassess after material changes to version, model, data, purpose, population, setting, workflow, prompt, retrieval, skill, tool, supplier, autonomy or regulation. Abnormal monitoring, a serious incident or extended disuse can also trigger review. Identify affected claims and repeat the necessary tests.

## 8. Hospital profile

Frontline users follow tool cards, review procedures and reporting rules. They report errors and overrides. Validators check whether people understand the instructions, whether errors decrease and whether access restrictions and manual alternatives work. Update the evidence package and return findings to GRACE.

## 9. Reporting and limitations

Include evidence both for and against deployment. Record data gaps, limits on generalization and untested scenarios in the decision record. Convert them into restrictions and monitoring requirements.

Select appropriate resources for the study, such as FUTURE-AI, DECIDE-AI, CONSORT-AI, SPIRIT-AI, TRIPOD+AI, STARD-AI, CLAIM or PROBAST+AI. Following a reporting guideline alone cannot establish evidence quality or replace ethical, regulatory or clinical judgment.

### RC9 implementation notes

Compare outcomes and action traces independently. Report load strata and false blocks alongside missed stops. [Checks](../docs/evidence.en.md)
