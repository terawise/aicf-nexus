# FORGE-AI

[English](04_FORGE_AI.en.md) · [繁中首頁](../README.zh-TW.md) · [雙語目錄](../LANGUAGES.md) · [規則索引](catalog.md)

醫療 AI 安全開發、採購與全生命週期工程框架

*Secure Development, Procurement and Lifecycle Engineering for Healthcare AI*

## 執行摘要

FORGE-AI 把治理要求嵌入專案管理、採購、Secure SDLC、AI/ML 工程、資料與知識管理、驗證、發布、變更及退場。它同時適用自建、採購、SaaS、API、開源模型、RAG、Agent、微調及共同研究。

## 1. 六個重疊生命週期

醫療 AI 專案同時受到專案管理、軟體開發、AI/ML、臨床保證、供應商與營運生命週期影響。只管理其中一條，容易出現程式已完成但資料法源未確認、模型已驗證但合約不允許監測，或系統已上線卻沒有更新與退場責任。

FORGE-AI 不要求把六條生命週期變成六套會議，而是把它們對齊到同一組 G0–G11 關卡。每個關卡明確指出各專業需要交付的最小產物與未完成時的處置。

- Project lifecycle
- System and software lifecycle
- Secure SDLC
- AI/ML and data lifecycle
- Clinical assurance lifecycle
- Operations and supplier lifecycle

只有把這些生命週期對齊，才能避免「專案完成」但資料、臨床、資安或監測尚未就緒。

## 2. G0–G11 關卡

關卡的功能是決定是否有足夠證據進入下一個風險狀態，而不是取代敏捷開發。團隊可以持續迭代程式、模型與流程，但在從沙盒進入試辦、從試辦進入正式營運或提高自主權前，必須重新確認需求、證據、責任與回復能力。

每個 gate 應有 entry criteria、reviewer、decision、exit criteria 與 evidence location。未通過時可選擇補件、縮小範圍、降低自主權或停止，而不是只分成通過與失敗。

G0/G1 在預算、詢價與時程承諾前完成。G2 把治理寫入 Charter。G3–G6 建立需求、資料、架構與安全工程。G7 進行驗證試辦。G8 發布。G9 監測。G10 變更與再驗證。G11 退場。

每一 Gate 必須有：入口條件、最低產物、責任人、評審者、決策、未通過處置與證據位置。

## 3. Build / Buy / Partner

自建、採購與合作路徑的控制重點不同，但風險不會因外包而消失。自建需重視可重現實驗、原始碼與 MLOps。採購需掌握資料流、版本、更新、SLA、事件通知與退出。研究合作則要處理 IRB、成果、IP、發表與計畫結束後的維運。

醫院應在 G1–G2 即決定主要路徑，並保留轉換方案。若供應商無法提供版本與驗證資訊，Decision Record 應降低可核准用途，而不是由院方自行假設其安全。

| 路徑 | 額外重點 |
| --- | --- |
| Build | 資料法源、實驗可重現、程式碼、模型、MLOps、IP 與維運能力 |
| Buy / SaaS | 資料流、模型／版本、SLA、事件通知、變更、證據、退出與移轉 |
| Partner / Research | 責任、IRB、資料與成果、IP、原始碼、發表、持續維運與終止 |

## 4. Kickoff Governance Baseline

正式 Kickoff 前，專案章程至少要寫入預定用途與非用途、責任角色、風險與法規待辦、資料與供應商邊界、驗證策略、發布方式、變更管理、人工替代與退場。沒有這些內容，治理容易在時程已承諾後才被動補入。

Kickoff 不是治理起點，而是確認治理已在 G0–G1 啟動的第一個正式證明點。若重大適用性問題仍未知，應把專案定義為探索或沙盒，不應直接承諾正式上線日期。

Project Charter 至少納入：用途與非用途、利益相關人、R/A 初分級、法規與研究判定、責任與 RACI、資料與模型策略、驗證主張、Secure SDLC、能力與訓練、供應商、監測、回復、變更與退場。

## 5. AI 工程資產

AI 系統的受控資產不只包括程式碼與模型，也包括資料集、特徵、提示、System Prompt、RAG 知識庫、規則、CQL、Agent Skill、工具定義、評估集與部署設定。這些資產任何一項變更，都可能改變輸出與風險。

每項資產需有擁有者、來源、版本、相依性、測試、核准與回復方式。資產清冊可形成 AI-BOM，支援事件追查、供應鏈風險與再驗證範圍判定。

模型、資料集、程式碼、Prompt、System Prompt、RAG 文件與索引、規則、Agent Skill、Tool schema、第三方 API、容器與部署設定均視為受控資產，至少具 owner、來源、版本／雜湊、授權、測試、核准、依賴與退場狀態。

## 6. Secure AI SDLC

Secure AI SDLC 把安全、隱私與濫用測試嵌入需求、設計、開發、驗證與發布，而不是在最後做一次弱點掃描。除傳統 SAST、DAST、SCA 與 secret scanning 外，還需處理提示注入、資料污染、模型竊取、越權工具呼叫、敏感資訊洩漏與不安全代理行動。

安全需求應與威脅模型及 Decision Record 相連。高副作用工具需採 allowlist、最小權限、人工閘與 fail closed，並在發布前演練停用、回復與人工替代。

- 安全需求、威脅模型、最小權限與秘密管理
- 程式與依賴掃描、SBOM／AI-BOM、模型與資料 provenance
- 訓練資料污染、提示注入、越權工具、模型竊取與資料外洩測試
- CI/CD、MLOps、簽章、部署分離、金絲雀、回復與變更審批
- 不以「只是 Prompt／知識庫更新」規避變更管理

## 7. 發布卷宗

Release Dossier 是某一版本能否上線的完整交接包。它整合核准用途、需求追溯、資產版本、驗證證據、已知限制、權限、監測、操作手冊、事件聯絡與 rollback，而不是只保存測試報告。

發布核准後，卷宗成為營運基線。任何監測、事件或變更都應能引用該版本，讓組織知道目前實際運行的系統與當初核准的系統是否一致。

Release Dossier 至少包含：核准用途與 Decision Record、Requirements、BOM、風險與威脅、驗證證據、CARE 角色、部署與權限、監測與告警、BCP／人工替代、rollback、供應商與變更條件。

## 8. 變更與再驗證

變更影響分析應判斷改變了什麼主張，而不是只看程式碼行數。更換模型、資料、Prompt、RAG 來源、工具、供應商、使用族群或自主權，都可能需要不同程度的回歸測試、PRISM 再驗證與 GRACE 再審。

預先定義變更類別與門檻，可讓例行維護快速通過，同時避免重大更新以「小版本」名義繞過治理。

模型、資料、Prompt、RAG、Skill、工具、介面、供應商、用途、族群、場域或自主權變更，均需先做 impact assessment。變更程度決定回歸測試、PRISM 再驗證、GRACE 再審與新發布基線。

## 9. 與其他領域交接

FORGE-AI 接收 ALIGN 的要求與 GRACE 的決策，將其寫入工程需求與專案關卡。CARE 指定可執行與核准的角色。PRISM 定義測試與證據。VITAL 接收發布基線與運行控制。交接完成的標準是對方能直接執行，而不是只收到一份參考文件。

ALIGN 提供要求。GRACE 提供決策與上限。CARE 提供具資格角色。PRISM 定義證據與接受標準。VITAL 接收核准的發布基線並執行運行控制。

## 10. 最小導入

資源有限的醫院可先從新案 intake、Project Charter、資產版本、發布卷宗與變更流程開始。這五項可快速建立最基本追溯，再逐步導入完整 Secure AI SDLC、自動化測試與 MLOps。

先建立 G0、G1、G2、G7、G8、G10 六個關鍵 Gate，再逐步深化資料、工程與供應商控制。未完成 G0 不應啟動正式採購或 Kickoff。

### RC9 實作對照

分別管理執行環境、工具及記憶版本。即使模型不變，擴充範圍仍於 G10 複查。 [檢查方式](../profiles/agentic-ai/profile.md)
