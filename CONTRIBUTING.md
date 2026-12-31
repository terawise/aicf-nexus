# Contributing

[繁體中文](CONTRIBUTING.zh-TW.md) · [English home](README.md) · [Bilingual index](LANGUAGES.md)

Use only fully synthetic inputs. Do not submit hospital documents, deployment details, private URLs, credentials, patient material or production logs, even in a screenshot.

1. Identify the rule or lifecycle gate and the decision it protects.
2. Describe the expected and observed outcome on a minimal fictional case.
3. For changes to the decision procedure, add an example that must stop and one that may proceed to review. Run `python -B -m unittest discover -s tests -v`.
4. Keep the [catalog](aicf_reference/catalog.json), [input contract](schemas/review.schema.json), documentation and test cases consistent. Record breaking changes and the handling of previous identifiers.
5. Explain evidence limitations, conflicts of interest and human responsibilities. A passing test cannot authorize clinical use.

See [scope and review](GOVERNANCE.md) and the [security policy](SECURITY.md).
