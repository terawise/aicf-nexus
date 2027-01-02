# AICF Nexus v1.0.0-rc.9

**Agentic AI governance and controlled evolution · 多智能體治理與受控改版**

[English](README.md) · [繁體中文](README.zh-TW.md) · [30 paired guides / 30 組雙語文件](LANGUAGES.md)

## English

The [agentic profile](profiles/agentic-ai/profile.en.md) follows two workers sharing a review hold. It tests delegation, action limits, withdrawal, receipt recovery and human handoff. Offline candidate comparisons are separate from execution. The [Taiwan review](profiles/hospital-tw/data.en.md) introduces a versioned source register. The [research map](docs/evidence.en.md) separates published work from preprints and identifies an experiment still to run.

The four review examples and six basic draft cases remain compatible. When either side supplies `agent_id` or `parent_task`, both identifiers must now be present and match on both sides. The new decision check is separate from the archival schema. No input grants authority.

## 繁體中文

[多智能體治理](profiles/agentic-ai/profile.md)以兩個共用覆核範圍的代理示範委派、動作限制、撤權、收據對帳及人工交接。候選改版另以離線方式比較。[臺灣資料審查](profiles/hospital-tw/data.md)新增可追溯版本的來源清冊。[研究對照](docs/evidence.md)分列已發表研究、預印本與尚待執行的實驗。

原有四個提案與六個基本草稿範例維持相容。任一側帶有 `agent_id` 或 `parent_task` 時，雙方都須提供兩個識別碼且相符。決議一致性檢查與封存格式分開，任何輸入皆無法核發權限。

## Reproduce / 重現方式

Python 3.10+ · Standard library only / 僅需標準函式庫

```sh
python -B -m unittest discover -s tests -v
python -B -m aicf_reference.runtime
```

The simulation yields one receipt and `authorized=false`. Synthetic software checks do not establish patient benefit, regulatory compliance or deployment readiness.

模擬結果為一筆收據及 `authorized=false`。合成案例只用於檢查程式行為，無法證明病人效益、法規符合性或上線準備已完成。
