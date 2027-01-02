# FORGE-AI

[繁體中文](04_FORGE_AI.md) · [English home](../README.md) · [Bilingual index](../LANGUAGES.md) · [Review rules](catalog.en.md)

*Secure Development, Procurement and Lifecycle Engineering for Healthcare AI*

## Executive summary

FORGE-AI puts requirements into project planning, procurement, secure development, AI and data engineering, validation, release, change and retirement. It covers in-house systems, purchased products, SaaS, APIs, open models, retrieval-augmented generation (RAG), agents, fine-tuning and research partnerships.

## 1. Six overlapping lifecycles

Coordinate the project lifecycle, systems and software engineering, secure development, AI and data management, clinical assurance, and operations and suppliers. A completed build may lack a lawful data source. A validated model may come with a contract that prevents monitoring. A live system may have no one responsible for updates or exit. Use common gates to check the minimum contribution from each discipline while preserving its methods.

## 2. Gates G0–G11

Iterate within a gate. Before moving from sandbox to pilot, from pilot to operation or to greater autonomy, reassess requirements, evidence, accountability and recovery. For each gate specify entry criteria, minimum artifacts, owner, reviewer, decision, exit criteria, response to gaps and evidence location. Options include more evidence, narrower scope, lower autonomy or a stop.

| Gates | Engineering responsibility |
|---|---|
| G0 and G1 | Define the proposal and screen it before pricing, budget or schedule commitments. |
| G2 | Establish a charter with governance obligations. |
| G3–G6 | Define requirements, control data, choose architecture and build securely. |
| G7 | Validate and conduct a controlled pilot when appropriate. |
| G8 | Approve the release baseline before deployment. |
| G9 | Monitor performance, incidents and actual use. |
| G10 | Assess changes and revalidate affected claims. |
| G11 | Retire the system and archive records. |

See the [complete gate table](00_CORE.en.md) for deliverables.

## 3. Build, buy or partner

Choose the main route at G1–G2 and keep an alternative. If a supplier cannot disclose version or validation information, narrow the proposed scope in the decision record and address any applicable hard stop.

| Route | Additional controls |
|---|---|
| Build | Data authority, reproducible experiments, code, model, MLOps, intellectual property and support capacity |
| Buy or SaaS | Data flow, model and version, service levels, incident notice, evidence, change, transition and exit |
| Partner or research | Responsibilities, ethics review, data, results, intellectual property, code, publication, ongoing operation and termination |

## 4. Governance baseline at kickoff

Use the charter to show that governance began at G0 and G1. Before kickoff document purpose and exclusions, stakeholders, preliminary risk and autonomy, pending regulatory and research questions, roles and decision rights, boundaries for data, models and suppliers, claims to test, secure development, training, release, monitoring, fallback, recovery, change and exit.

When a material applicability issue is unresolved, restrict the work to exploration or a sandbox. Defer the commitment to a production date.

## 5. AI engineering assets

Maintain an AI bill of materials. Track code, models, datasets, features, prompts and system instructions, retrieval sources and indexes, rules and Clinical Quality Language (CQL), agent skills, tool definitions, third-party APIs, evaluation sets, containers and deployment settings.

For each asset retain owner, origin, version or digest, license, dependencies, tests, approval, rollback and retirement status. Use this inventory to trace incidents, assess suppliers and identify revalidation needs.

## 6. Secure AI development lifecycle

Connect security, privacy and misuse tests to requirements, threat models and the decision record throughout design, development, validation and release.

- Specify security requirements, least privilege and secret management.
- Use static, dynamic, dependency and secret checks. Track software and AI components and model and data provenance.
- Test defenses against data contamination, prompt injection, unauthorized tools, model theft, information exposure and unsafe agent actions.
- Separate build and deployment responsibilities. Control CI/CD, MLOps, signing, phased rollout, rollback and change approval.
- For consequential tools require explicit permission, human review and safe refusal when checks fail. Rehearse shutdown, recovery and manual alternatives.
- Assess prompt and knowledge-base updates under change control.

## 7. Release dossier

Hand over the approved use and decision, traceable requirements, versioned inventory, risk and threat assessment, validation and limitations, CARE roles, deployment and access settings, monitoring and alerts, instructions and incident contacts, continuity and manual fallback, rollback, supplier obligations and change criteria.

After approval, this dossier becomes the operational baseline. Link every monitoring observation, incident and change to it so reviewers can check the actual deployment against the release decision.

## 8. Change and revalidation

Assess affected claims whenever a model, data source, prompt, retrieval corpus, skill, tool, interface, supplier, purpose, population, location or autonomy changes. Define change classes and thresholds in advance. Determine regression coverage, PRISM revalidation, GRACE reconsideration and a new release baseline by impact. Even a small change can alter clinical use.

## 9. Handoffs

ALIGN supplies requirements. GRACE supplies decisions and ceilings. CARE identifies qualified operators and approvers. PRISM defines the evidence and acceptance criteria. FORGE incorporates these in requirements and gates. VITAL receives the approved baseline and implements runtime checks. Confirm the receiving team can act on the handoff.

## 10. Minimum implementation

Begin with intake, a charter, asset versioning, release dossiers and change records. Prioritize G0, G1, G2, G7, G8 and G10, then deepen data, engineering and supplier controls, automated tests and MLOps. Complete G0 before formal procurement or kickoff.

### RC9 implementation notes

Version the harness, tools and memory independently. Reassess scope at G10 even when the model is unchanged. [Checks](../profiles/agentic-ai/profile.en.md)
