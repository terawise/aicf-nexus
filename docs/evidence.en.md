# Research map and evaluation plan

[繁體中文](evidence.md) · [Profile](../profiles/agentic-ai/profile.en.md) · [Home](../README.md)

These are design choices derived from selected sources. They confer no endorsement. See [ALIGN](../profiles/hospital-tw/data.en.md) for regulatory applicability.

## Governance and published studies

| Source | Domain | What to check |
|---|---|---|
| [CHAI Unified T&E](https://rai-content.chai.org/en/latest/agentic/chai_unified_framework_v2.html) | PRISM | Cross actions with privacy, agent interaction and safety risks. Record test gaps. |
| [AMA](https://www.ama-assn.org/system/files/governance-framework-agentic-ai.pdf#page=1) | GRACE | Name the clinical function, evidence, limits and accountable person. |
| [NIST](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems) | CARE | Bind the initiator and narrow authority at every delegation. |
| [OWASP ACS](https://genai.owasp.org/resource/agent-control-standard-acs/) | VITAL | Check real tool effects at dispatch, including aliases. |
| [IMDA](https://www.imda.gov.sg/-/media/imda/files/about/emerging-tech-and-research/artificial-intelligence/mgf-for-agentic-ai.pdf#page=10) | CARE | Test timely intervention and resistance to automation bias. |
| [Agentic profiles · Nature](https://www.nature.com/articles/s41586-026-10805-z) | GRACE | Describe autonomy, efficacy, goal complexity and generality separately. |
| [HealthFlow · npj Digital Medicine](https://www.nature.com/articles/s41746-026-03097-0) | FORGE | Preserve method and dataset constraints when extracting reusable strategies. |
| [Xiong et al. · ACL 2026](https://aclanthology.org/2026.acl-long.27/) | VITAL | Test misleading memory even after a successful run. |

## Preprints for test design

| Source | Domain | What to check |
|---|---|---|
| [MedicalHarness](https://arxiv.org/abs/2610.05778) | FORGE | Change one harness component at a time for each model and task. |
| [MedHarnessBench](https://arxiv.org/abs/2610.15714) | PRISM | Score task outcomes and process separately. Inspect evidence match, continuity and authority. |
| [Stop Means Stop](https://arxiv.org/abs/2607.14166) | VITAL | Exercise sibling branches during a pause or cancellation. |
| [Sage-Med-Harness](https://arxiv.org/abs/2612.02356) | FORGE | Check dependency compatibility and tool replacements independently. |
| [OpenLoopEvolve](https://arxiv.org/abs/2608.09380) | GRACE | Version loop policies. Keep the parent, paired results and rollback plan. |
| [From Failures to Evolution](https://arxiv.org/abs/2612.33053) | PRISM | Specify the required behavior before changing a harness. |

## An experiment still to run

[Mixed workloads](https://www.nature.com/articles/s44401-026-00077-0) and [explicit status extraction](https://pubmed.ncbi.nlm.nih.gov/42901486/) illustrate why task and load matter. Compare single-worker and orchestrated runs with and without an additional research verifier. Hold mandatory human review and hard stops fixed. Use the same model, tools, synthetic cases, time and cost caps. Test ordinary and peak load. Lock reference outcomes independently before the run.

Report actual forbidden effects per prohibited attempt, false blocks per eligible task, duplicates, unacknowledged transfers per transfer, p95 latency and total cost per verified completion including retries. Report paired uncertainty and denominators. Mark empty strata unevaluated. Pause the candidate on any critical miss. A local test pass supplies no clinical performance estimate.
