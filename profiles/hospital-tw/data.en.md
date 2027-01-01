# Taiwan | Data use and output review

[繁體中文](data.md) · [Hospital profile](HOSPITAL_PROFILE.en.md) · [Home](../../README.md)

Use this worksheet to ask a responsible reviewer which regime applies. The public [register](requirements.json) uses a shared [schema](../../schemas/requirement-register.schema.json). All applicability fields start at `UNASSESSED`. A null date denotes no date recorded. Check primary sources before each decision. Keep annotated copies private.

## 1. Record the source and purpose

At G1 and G4 distinguish hospital-held records from insurer data under Article 3. A reimbursement code or exchange format alone cannot decide provenance. Apply HS-02 to unresolved basis, sensitivity or flows. Review local data separately for privacy, health and research obligations. Article 10 has a separate public duty route. Under Article 11 verify the plan, ethics review documents, approval, users, scope, term and designated environment. Consult specialists for other routes.

## 2. Check outputs and changes

For Article 11 work, apply the prescribed transfer process. Under Article 18 of the management regulations, block results outside the approved plan, files, models or parameters containing raw files, and identifiable results. Review indexes, logs, cached content and memory as an additional engineering precaution. `EXPORT_REVIEW` only routes to the responsible reviewer. An unknown fact holds the output. Review changes and extensions before execution and obtain required approval. Check reporting obligations and, where triggered, [industry benefit rules](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=L0060046).

## 3. Source register · 2027-01-02

| Source | Review scope | Gates |
|---|---|---|
| [TW-AI-16](https://law.nstc.gov.tw/LawContent.aspx?id=GL000592&kw=%E4%BA%BA%E5%B7%A5%E6%99%BA%E6%85%A7&media=print) | Sector mapping | G1, G10 |
| [TW-RISK](https://moda.gov.tw/press/bulletin/20086) | AI risk review | G1, G3 |
| [TW-NHI-11](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=L0060042) | Secondary use of insurer data | G1, G4, G10, G11 |
| [TW-NHI-18](https://law.moj.gov.tw/LawClass/LawAll.aspx?PCode=L0060045) | Article 11 plan and output transfer | G4, G8, G9, G10 |
| [TW-GEN](https://dep.mohw.gov.tw/DOMA/cp-999-86695-106.html) | Generative AI in healthcare institutions | G1, G7, G9 |
| [TW-GMLP](https://www.fda.gov.tw/TC/siteListContent.aspx?id=50868&sid=310) | AI medical devices | G5, G7, G9, G10 |
| [TS-42119-3](https://www.iso.org/standard/85072.html) | AI system verification and validation | G7, G10 |
| [TS-24971-2](https://www.iso.org/standard/24971-2?browse=tc) | ML medical devices excluding those using LLMs or generative AI | G1, G3 |
| [PAS-63621](https://webstore.iec.ch/en/publication/100814) | AI device data lifecycle | G4, G11 |

Keep the Artificial Intelligence Basic Act, the ministry risk framework and sector rules distinct from internal R0–R5. The Act was promulgated on 2026-01-14. The register applies [Article 13](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=A0030133) for the effective date. See the [commencement order](https://gazette.nat.gov.tw/EG_FileManager/eguploadpub/eg032144/ch01/type1/gov01/num1/Eg.htm) for the NHI Act. Recheck the decision owner, rationale, exceptions, evidence and impacted gates when a source changes. Retain prior versions.

Apply the Ministry's generative AI guidance to the adoption review when testing touches real patients' data or clinical workflows. E2 is an internal example threshold. Resolve device status under HS-03. For relevant devices, consider TFDA guidance on human–AI teams, independent testing, subgroups, monitoring and retraining. ISO/IEC TS 42119-3 supports V&V. IEC PAS 63621 addresses device data management. ISO/TS 24971-2 excludes ML medical devices employing LLMs or generative AI. Check the product boundary and full texts before any claim. Only public scope summaries were used here.
