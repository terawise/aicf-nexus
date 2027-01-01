# 臺灣｜資料使用與成果攜出審查

[English](data.en.md) · [醫院導入範例](HOSPITAL_PROFILE.md) · [首頁](../../README.zh-TW.md)

由權責人員釐清個案適用規範。公開[清冊](requirements.json)採用共用[格式](../../schemas/requirement-register.schema.json)，適用狀態預設為 `UNASSESSED`。空白日期表示未登錄。每次決議前回查原始來源，填妥的紀錄留在受控環境。

## 1. 先查來源與用途

G1 與 G4 分辨院內自有病歷及條例第 3 條定義的保險人健保資料。僅憑申報代碼或交換格式無法判定。法源、敏感度或流向不清時依 HS-02 停止。院內資料另查個資、醫療及研究規範。第 10 條執行法定職務有另定程序。第 11 條案件須查計畫、倫理審查文件、核准紀錄、使用者、範圍、期間及指定環境。其他途徑交由專業人員判定。

## 2. 查核成果與變更

第 11 條案件依指定方式攜出。管理辦法第 18 條限制與核准計畫不符的成果、含原始檔的檔案、模型及參數，以及含可識別個人身分資料的結果。另把索引、日誌、暫存與代理記憶納入工程檢查。`EXPORT_REVIEW` 只代表送交權責人審查。資訊不明時暫緩攜出。修正、變更或展延須先取得必要核准。另查成果報告及適用的[產業利益回饋規定](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=L0060046)。

## 3. 來源清冊 · 2027-01-02

| 來源 | 判定範圍 | 關卡 |
|---|---|---|
| [TW-AI-16](https://law.nstc.gov.tw/LawContent.aspx?id=GL000592&kw=%E4%BA%BA%E5%B7%A5%E6%99%BA%E6%85%A7&media=print) | 目的事業主管機關規範對照 | G1, G10 |
| [TW-RISK](https://moda.gov.tw/press/bulletin/20086) | AI 風險審查 | G1, G3 |
| [TW-NHI-11](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=L0060042) | 保險人健保資料特定目的外利用 | G1, G4, G10, G11 |
| [TW-NHI-18](https://law.moj.gov.tw/LawClass/LawAll.aspx?PCode=L0060045) | 第 11 條計畫及成果攜出 | G4, G8, G9, G10 |
| [TW-GEN](https://dep.mohw.gov.tw/DOMA/cp-999-86695-106.html) | 醫療機構生成式 AI | G1, G7, G9 |
| [TW-GMLP](https://www.fda.gov.tw/TC/siteListContent.aspx?id=50868&sid=310) | 人工智慧醫療器材 | G5, G7, G9, G10 |
| [TS-42119-3](https://www.iso.org/standard/85072.html) | AI 系統驗證與確認 | G7, G10 |
| [TS-24971-2](https://www.iso.org/standard/24971-2?browse=tc) | 機器學習醫材，排除使用大型語言模型或生成式 AI 者 | G1, G3 |
| [PAS-63621](https://webstore.iec.ch/en/publication/100814) | AI 醫材資料生命週期 | G4, G11 |

《人工智慧基本法》、數發部風險分類框架、目的事業主管機關規範與內部 R0–R5 分開記錄。基本法於 2026-01-14 公布，清冊依[中央法規標準法第 13 條](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=A0030133)記錄發生效力日期。健保資料管理條例另見[施行令](https://gazette.nat.gov.tw/EG_FileManager/eguploadpub/eg032144/ch01/type1/gov01/num1/Eg.htm)。來源更新時保留前版，複查權責人、理由、例外、證據及受影響關卡。

測試涉及真實病人資料或臨床流程時，參照衛福部生成式 AI 指引進行導入審查。E2 為內部示範門檻。醫材路徑依 HS-03 釐清。適用醫材參考食藥署原則，查驗人機團隊、獨立測試、子群、監測與再訓練。ISO/IEC TS 42119-3 涵蓋驗證與確認。IEC PAS 63621 涵蓋醫材資料管理。ISO/TS 24971-2 排除使用大型語言模型或生成式 AI 的機器學習醫材。此處只參照公開範圍摘要，主張符合性前須確認產品邊界及完整條文。
