# Secure AI SDLC checklist

## Requirements and architecture

- [ ] Security, privacy, safety and misuse requirements are testable.
- [ ] Trust boundaries, data flows, tools, agents and external services are documented.
- [ ] Least privilege, separation of duties and recovery paths are designed.

## Data, model and knowledge supply chain

- [ ] Provenance, license, lawful basis, quality and representativeness are recorded.
- [ ] Dataset, model, prompt, RAG corpus, skill, tool and dependency versions are registered.
- [ ] Poisoning, prompt injection, model theft and unsafe deserialization risks are addressed.

## Build and training

- [ ] Source review, SAST, SCA, secret scanning and secure build controls are active.
- [ ] Experiments, parameters, seeds, evaluations and approvals are reproducible.
- [ ] Training / validation / test separation and leakage checks are documented.

## Verification and release

- [ ] Functional, security, privacy, robustness, fairness and human-factors tests pass.
- [ ] Red-team and abuse tests cover the applicable AI threat model.
- [ ] Release baseline, SBOM / AI-BOM, rollback, kill switch and continuity plan are tested.

## Operations and change

- [ ] Telemetry, drift, incidents, overrides, adoption and cost are monitored.
- [ ] Model, data, prompt, knowledge, tool, supplier and intended-use changes trigger impact analysis.
- [ ] Retraining or material change cannot bypass regression, revalidation and readmission.
