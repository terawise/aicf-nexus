# AICF Nexus 醫療 AI 治理與執行安全

[English](README.md) · **繁體中文** · [雙語目錄 / Bilingual index](LANGUAGES.md)

**公開研究候選版 v1.0.0-rc.9**　葉兆哲 Chau-Che (Bob) Yeh

[總綱](docs/00_CORE.md) · [臺灣醫院導入範例](profiles/hospital-tw/HOSPITAL_PROFILE.md) · [版本差異](CHANGELOG.zh-TW.md)

某個 AI 工具獲准產生摘要草稿，是否也能直接通知病人？如果草稿產生後才發現檢體不符，或使用者的權限剛被撤銷，系統會在哪一步停下來？

VITAL–GRACE 把問題拆成兩次判斷。**GRACE-AI** 記錄誰能核准、核准哪些用途、哪些風險由誰承擔。**VITAL-AI** 在每次動作前重新核對權限、資料來源與動作範圍。AICF Nexus 把這兩項判斷接上人員能力、工程、法規與驗證證據，讓日後的變更也能追溯。

> 這是個人研究成果。範例全用合成資料，程式示範送審分流、草稿檢查與離線代理模擬，沒有臨床寫入、對外通知或核准上線的功能。尚未驗證臨床效益。

總綱、六大領域、臺灣醫院導入文件和八份 SOP 均可從頁首切換語言。[文件對照表](LANGUAGES.md)可直接開啟任一語言的章節。12 份空白範本的中英文欄位並列，兩種語言共用一套判斷規則。

## RC9｜多智能體治理與受控改版

當一個代理等待人工覆核，另一個代理還能送出通知嗎？範例示範同一授權範圍的暫停、收據遺失後的對帳及排隊後撤權。所有動作都在記憶體中模擬。改版建議另經獨立評估，程式無法自行發布。

[操作與 12 組驗收案例](profiles/agentic-ai/profile.md) · [臺灣資料審查](profiles/hospital-tw/data.md) · [研究對照](docs/evidence.md)

## 先動手跑一次

在專案根目錄使用 Python 3.10 以上版本。無須安裝套件、連網或取得模型金鑰。

```sh
python -B -m aicf_reference examples/review.json
python -B -m aicf_reference.replay
python -B -m aicf_reference.runtime
python -B -m unittest discover -s tests -v
```

第一個指令會顯示 `COMMITTEE_REVIEW`。所有分流結果的 `authorized` 都是 `false`。第二個指令重播六個草稿情境，包含來源缺漏、檢體錯配、嘗試通知、撤權與步數用盡。第三個指令模擬兩個代理共用授權，預期只會有一筆模擬收據。第四個指令執行完整測試。

可把第一行的檔名替換成下列範例，觀察單一條件如何改變處置。

| 合成案例 | 判斷依據 | 預期結果 | 下一步 |
|---|---|---|---|
| [review.json](examples/review.json) | 模擬庫存分類查詢，送審欄位完整 | COMMITTEE_REVIEW | 交由委員會判斷 |
| [escalate.json](examples/escalate.json) | 尚未釐清是否使用外部服務 | EXPERT_REVIEW | 請專業人員確認資料流向 |
| [incomplete.json](examples/incomplete.json) | HS-06 尚未填答 | INCOMPLETE | 補齊停用、回復與人工替代的評估 |
| [stop.json](examples/stop.json) | HS-06 已確認有缺口 | STOP | 停止流程，改善後重新評估 |

## 各角色從哪裡開始

| 工作 | 建議先讀 | 要留下的紀錄 |
|---|---|---|
| 判斷適用規範 | [ALIGN-AI](docs/01_ALIGN_AI.md) | 要求、來源、效力與適用理由 |
| 審案與分配責任 | [GRACE-AI](docs/02_GRACE_AI.md) | [決議範本](templates/DECISION_RECORD.md)、範圍、期限及停止條件 |
| 訓練與授權 | [CARE-AI](docs/03_CARE_AI.md) | 能力、可執行的工作及撤權條件 |
| 採購、開發與改版 | [FORGE-AI](docs/04_FORGE_AI.md) | 版本、驗收、發布及回復計畫 |
| 獨立驗證 | [PRISM-AI](docs/05_PRISM_AI.md) | 證據、適用族群、限制及監測 |
| 控制代理行動 | [VITAL-AI](docs/06_VITAL_AI.md) | 動作前檢查、覆核、停止與稽核紀錄 |

[總綱](docs/00_CORE.md)以七類共用紀錄串起 G0 至 G11。實際導入可先看[五問卡](profiles/hospital-tw/job-aids/AI_USE_FIVE_QUESTIONS.md)、[工具卡與控制包](profiles/hospital-tw/cards.md)和[八份標準作業程序](profiles/hospital-tw/HOSPITAL_PROFILE.md)。新案立案對應 SOP-06，監測與升級對應 H-06。

## 公開研究範圍

- [規則索引](docs/catalog.md)包含 12 題快篩、11 項停止條件與 24 項控制。各領域分數只用來找缺口。任何一項否決成立，都無法用高分抵銷。
- [執行架構](architecture/README.zh-TW.md)說明如何把執行、評估與改善分開。[評估設計](docs/evaluation.zh-TW.md)區分目前可重現的行為及未來要驗證的問題。
- 可下載[空白範本](templates/README.md)自行評估。完成的表單、內部紀錄、臨床資料與憑證應留在受控環境。公開討論只接受合成範例。
- 參與前請參閱[參與方式](CONTRIBUTING.zh-TW.md)、[專案治理](GOVERNANCE.zh-TW.md)與[安全政策](SECURITY.zh-TW.md)。
- 引用請見 [CITATION.cff](CITATION.cff)。程式碼採 [Apache-2.0](LICENSE-CODE)，文件與範本採 [CC BY 4.0](LICENSE-DOCUMENTATION)。本計畫沒有機構背書，也不提供認證、醫材許可或法規符合性結論。
