# Maintaining the framework

[繁體中文](GOVERNANCE.zh-TW.md) · [English home](README.md) · [Bilingual index](LANGUAGES.md)

The maintainer reviews changes to the research repository. Decisions taken here have no authority over a healthcare institution or any patient workflow.

| Change | Evidence to include |
|---|---|
| Editorial clarification | Link to the passage and intended interpretation |
| Routing, schema or control change | Old and new case outcomes, affected IDs, version boundary, migration and regression tests |
| New domain guidance | Public source, jurisdiction, scope, access date and open questions |
| Claim about effectiveness | Protocol, comparator, denominator, uncertainty and limitations |

A maintainer should not approve a clinical effectiveness claim on the strength of a software demonstration. Record disagreements and practical limits. Never add real records to illustrate an issue.

## Public release process

1. Verify scope against the public file inventory. Exclude secrets, organization-specific forms, identities of participants, raw assessments and clinical material.
2. Confirm the candidate number in VERSION, CITATION.cff, package metadata and changelog. Reproduce all documented commands from a fresh checkout.
3. Review changed controls and licensing. Publish a versioned prerelease with specific limitations.
4. Correct errors in a new version and describe affected releases. Never silently change a released decision rule.
