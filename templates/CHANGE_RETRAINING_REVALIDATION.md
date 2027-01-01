# Change, retraining and revalidation record / 變更、再訓練與再驗證紀錄

[English](../README.md) · [繁體中文](../README.zh-TW.md) · [All templates / 範本目錄](README.md)

> For private completion only. Use synthetic examples in public.
> 請在受控環境填寫，公開討論僅使用合成資料。

## Change description / 變更說明

- Current released version / 現行發布版本
- Proposed version / 擬議版本
- Change owner and date / 變更負責人與日期
- Trigger: model / data / prompt / RAG / skill / tool / interface / supplier / use / population / policy / infrastructure / 觸發項目含模型、資料、提示詞、檢索增強生成、技能、工具、介面、供應商、用途、族群、政策或基礎設施

## Impact analysis / 影響分析

- Intended-use change / 預定用途變更
- Risk / autonomy change / 風險或自主程度變更
- Regulatory or medical-device implication / 法規或醫療器材影響
- Data and privacy implication / 資料與隱私影響
- Security threat-model change / 資安威脅模型變更
- Clinical, human-factors and continuity implication / 臨床、人因與作業持續影響

## Required evidence / 必要證據

- Regression suite / 回歸測試組
- Local revalidation / 在地再驗證
- Bias / subgroup analysis / 偏誤與子群分析
- Security and red-team tests / 資安與紅隊測試
- User training / disclosure update / 使用者訓練及告知更新
- Rollback and migration test / 回復與移轉測試

## Decision / 決議

- [ ] Minor controlled change / 受控小幅變更
- [ ] G10 revalidation required / 須執行 G10 再驗證
- [ ] GRACE-AI readmission required / 須交 GRACE-AI 重新准入審查
- [ ] New project / intended-use assessment required / 須重新評估立案或預定用途
- [ ] Reject / 否決
- Approval, conditions and effective date / 核准、附帶條件與生效日期

## Offline candidate comparison / 離線候選改版比較

- Parent revision, candidate and one proposed difference / 前版、候選版及單一變更
- Failure trace reference, required behavior and counterexample / 失敗紀錄參照、預期行為及反例
- Frozen evaluation rules, independent reviewer, paired outcomes / 固定評分規則、獨立審查者與配對結果
- Held-out coverage, exposed cases retired, regression decision / 盲測涵蓋範圍、已揭露題目汰換與回歸判定
- Monitoring owner, freeze trigger, rollback verification, G10 record / 監測人、凍結條件、回復驗證與 G10 紀錄
