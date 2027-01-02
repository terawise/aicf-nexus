# 研究對照與評估計畫

[English](evidence.en.md) · [導入範例](../profiles/agentic-ai/profile.md) · [首頁](../README.zh-TW.md)

以下是依選定來源提出的設計選擇，未獲所列機構背書。法規適用性另見 [ALIGN](../profiles/hospital-tw/data.md)。

## 治理框架與已發表研究

| 來源 | 領域 | 驗證重點 |
|---|---|---|
| [CHAI Unified T&E](https://rai-content.chai.org/en/latest/agentic/chai_unified_framework_v2.html) | PRISM | 交叉比對動作、隱私、代理互動與病安，標記未測項目。 |
| [AMA](https://www.ama-assn.org/system/files/governance-framework-agentic-ai.pdf#page=1) | GRACE | 逐項標明臨床職能、證據、權限及責任人。 |
| [NIST](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems) | CARE | 追溯發起人，逐層限縮委派範圍。 |
| [OWASP ACS](https://genai.owasp.org/resource/agent-control-standard-acs/) | VITAL | 在實際呼叫處檢查副作用，包括不同名稱的同類工具。 |
| [IMDA](https://www.imda.gov.sg/-/media/imda/files/about/emerging-tech-and-research/artificial-intelligence/mgf-for-agentic-ai.pdf#page=10) | CARE | 測試及時接手及辨識錯誤建議的能力。 |
| [Agentic profiles · Nature](https://www.nature.com/articles/s41586-026-10805-z) | GRACE | 分別說明自主性、任務達成能力、目標複雜度及通用性。 |
| [HealthFlow · npj Digital Medicine](https://www.nature.com/articles/s41746-026-03097-0) | FORGE | 提取可重用策略時保留資料集及方法限制。 |
| [Xiong et al. · ACL 2026](https://aclanthology.org/2026.acl-long.27/) | VITAL | 即使前次執行成功，仍要測試誤導性記憶。 |

## 可供測試設計參考的預印本

| 來源 | 領域 | 驗證重點 |
|---|---|---|
| [MedicalHarness](https://arxiv.org/abs/2610.05778) | FORGE | 依模型、任務逐項比較執行環境元件。 |
| [MedHarnessBench](https://arxiv.org/abs/2610.15714) | PRISM | 任務成果和過程分開評分。檢查證據歸屬、連續性與權限。 |
| [Stop Means Stop](https://arxiv.org/abs/2607.14166) | VITAL | 暫停或取消時，測試平行分支能否停止。 |
| [Sage-Med-Harness](https://arxiv.org/abs/2612.02356) | FORGE | 獨立檢查相依元件相容性與替代工具。 |
| [OpenLoopEvolve](https://arxiv.org/abs/2608.09380) | GRACE | 迴路策略版本化。保留前版、配對結果與回復計畫。 |
| [From Failures to Evolution](https://arxiv.org/abs/2612.33053) | PRISM | 先定義驗收行為，再修正執行環境。 |

## 尚待執行的比較實驗

[混合任務研究](https://www.nature.com/articles/s44401-026-00077-0)與[明確狀態擷取研究](https://pubmed.ncbi.nlm.nih.gov/42901486/)顯示任務類型及負載都值得分層比較。分別針對單一代理與多代理調度，測試有無額外研究用驗證器的差異。保留必要人審及硬性停止條件，固定模型、工具、合成案例、時間與成本上限。測試一般及尖峰負載。獨立評估者事先固定參考答案。

報告禁止動作實際生效數占禁止嘗試數的比例、合格任務誤擋率、重複生效數、未接手比例、延遲第 95 百分位及每件確認完成任務的總成本，包含重試。揭露配對差異的不確定性及分母。無樣本時標記未評估。關鍵漏攔即暫停候選版。本機測試結果無法估計臨床成效。
