# 如何參與

[English](CONTRIBUTING.md) · [繁中首頁](README.zh-TW.md) · [雙語目錄](LANGUAGES.md)

僅使用完整合成的輸入。請勿提交院內文件、部署細節、私有網址、憑證、病人資料或正式環境日誌，截圖也不例外。

1. 指出規則或生命週期關卡，以及它保護的決策。
2. 用最小的虛構案例說明預期及實際結果。
3. 修改判斷流程時，至少提供一件應停止及一件可送審的案例。執行 `python -B -m unittest discover -s tests -v`。
4. 讓[規則清冊](aicf_reference/catalog.json)、[輸入格式](schemas/review.schema.json)、文件及測試一致。說明不相容的變更及舊編號的處理方式。
5. 說明證據限制、利益衝突與人員責任。測試通過無法授權臨床使用。

請一併閱讀[專案治理](GOVERNANCE.zh-TW.md)及[安全政策](SECURITY.zh-TW.md)。
