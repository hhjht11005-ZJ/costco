# 好市多賣場特價（Costco Taiwan Deals Tracker）

手機優先的台灣好市多特價查詢頁：波段／分類篩選、即時搜尋、排序、想買清單與總額試算，可加到手機主畫面當 App 用。

## 使用方式

- 直接開啟 `index.html`（或 GitHub Pages 網址）即可查詢，不需安裝、不需 build。
- 點商品右上角 ♥ 加入想買清單，底部摘要列會顯示總件數、預估特價總額與共省金額；點摘要列可調整數量、刪除，或複製採買清單貼到 LINE。
- 點 ITEM 編號可一鍵複製；搜尋框可查商品名、規格或編號（可含或不含 `#`）。
- 「更新」會重新抓取 `data/deals.json`；離線或抓取失敗時自動改用本機快取或內建快照。
- 「主畫面」按鈕有 iOS Safari / Android Chrome 加到主畫面的步驟說明。
- 「匯入」可貼上 JSON 陣列覆寫本機顯示資料，或一鍵還原預設快照（只影響這支裝置）。

## 資料更新

- 商品資料在 `data/deals.json`，格式為 `{ updatedAt, source, checkStatus, items: [...] }`，每筆含 `id`（ITEM 編號）、`waveId`（`mvm` 年節特別優惠／`hot` 限時優惠／`weekday` 平日限定／`cny` 新春年貨）、`wavePeriod`、`category`、`name`、`spec`、`originalPrice`、`salePrice`、`discount`、`note`、`url`。查不到的價格填 `null`，頁面會標示「以賣場標價為準」，不要編造價格。
- `scripts/update_deals.py`（只用 Python 標準函式庫）每天由 GitHub Actions 執行，連線檢查官網優惠頁並更新 `updatedAt` 與 `checkStatus`；官網品項多以圖片呈現且有防爬蟲，腳本不解析價格，失敗時保留既有 `items` 不清空。商品價格請人工查證官網後更新 `deals.json`，並同步更新 `index.html` 內建快照（`const SNAPSHOT = ...`）。
- GitHub Actions（`.github/workflows/update-deals.yml`）每天 00:00 UTC（台灣 08:00）自動執行，也可在 Actions 頁面手動觸發；`data/deals.json` 有變更才會 commit 並 push。需在 repo 設定開啟 Actions 的 Read and write permissions。

## 注意

價格、限購與庫存以好市多賣場及官網公告為準；線上價與賣場價可能不同。本專案為個人查詢工具，與 Costco 無隸屬關係。
