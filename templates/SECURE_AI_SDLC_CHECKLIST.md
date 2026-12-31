# Secure AI SDLC checklist / AI 安全開發生命週期檢核表

[English](../README.md) · [繁體中文](../README.zh-TW.md) · [All templates / 範本目錄](README.md)

> For private completion only. Use synthetic examples in public.
> 請在受控環境填寫，公開討論僅使用合成資料。

## Requirements and architecture / 需求與架構

- [ ] Security, privacy, safety and misuse requirements are testable. / 資安、隱私、安全與防範濫用的需求均可測試。
- [ ] Trust boundaries, data flows, tools, agents and external services are documented. / 已記錄信任邊界、資料流、工具、代理與外部服務。
- [ ] Least privilege, separation of duties and recovery paths are designed. / 已規劃最小權限、權責分立與回復路徑。

## Data, model and knowledge supply chain / 資料、模型與知識供應鏈

- [ ] Provenance, license, lawful basis, quality and representativeness are recorded. / 已記錄來源、授權、法源、品質及代表性。
- [ ] Dataset, model, prompt, RAG corpus, skill, tool and dependency versions are registered. / 已登錄資料集、模型、提示詞、RAG 語料庫、技能、工具及相依套件版本。
- [ ] Poisoning, prompt injection, model theft and unsafe deserialization risks are addressed. / 已處理資料污染、提示注入、模型竊取與不安全反序列化風險。

## Build and training / 建置與訓練

- [ ] Source review, SAST, SCA, secret scanning and secure build controls are active. / 已啟用原始碼審查、靜態分析、軟體組成分析、機密掃描與安全建置控制。
- [ ] Experiments, parameters, seeds, evaluations and approvals are reproducible. / 實驗、參數、隨機種子、評估和核准紀錄可供重現查核。
- [ ] Training / validation / test separation and leakage checks are documented. / 已記錄訓練、驗證與測試資料的分隔及洩漏檢查。

## Verification and release / 驗證與發布

- [ ] Functional, security, privacy, robustness, fairness and human-factors tests pass. / 功能、資安、隱私、穩健性、公平性與人因測試均通過。
- [ ] Red-team and abuse tests cover the applicable AI threat model. / 紅隊與濫用測試涵蓋適用的 AI 威脅模型。
- [ ] Release baseline, SBOM / AI-BOM, rollback, kill switch and continuity plan are tested. / 已驗證發布基線、軟體與 AI 清冊、回復、停用開關及作業持續計畫。

## Operations and change / 營運與變更

- [ ] Telemetry, drift, incidents, overrides, adoption and cost are monitored. / 已監測運行資料、漂移、事件、覆寫、採納與成本。
- [ ] Model, data, prompt, knowledge, tool, supplier and intended-use changes trigger impact analysis. / 模型、資料、提示詞、知識庫、工具、供應商與預定用途變更都會觸發影響分析。
- [ ] Retraining or material change cannot bypass regression, revalidation and readmission. / 再訓練或重大變更必須經過回歸測試、再驗證與重新准入。
