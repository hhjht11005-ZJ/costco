#!/usr/bin/env python3
"""每日檢查台灣好市多官網優惠頁，更新 data/deals.json 的 updatedAt 與 checkStatus。

只使用 Python 標準函式庫。官網優惠品項多以圖片呈現且有防爬蟲機制，
本腳本不嘗試解析商品價格；連線成功時更新檢查時間與狀態，
連線失敗時也只記錄狀態，永遠保留既有 items 不清空。
商品資料請人工查證後更新 data/deals.json（或用頁面的「匯入」功能在本機覆寫）。
"""
import json
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "deals.json"
URLS = [
    "https://www.costco.com.tw/savings",
    "https://www.costco.com.tw/c/hot-buys",
]
TAIPEI = timezone(timedelta(hours=8))


def check_url(url: str) -> str:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; costco-deals-tracker/1.0)"},
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return f"{url} HTTP {resp.status}"
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return f"{url} 連線失敗（{exc}）"


def main() -> int:
    if not DATA_FILE.exists():
        print(f"找不到 {DATA_FILE}，不建立空資料。", file=sys.stderr)
        return 1
    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        print(f"deals.json 讀取失敗，保留原檔不更動：{exc}", file=sys.stderr)
        return 1

    items = data.get("items")
    if not isinstance(items, list) or not items:
        print("deals.json 的 items 為空或格式錯誤，保留原檔不更動。", file=sys.stderr)
        return 1

    results = [check_url(u) for u in URLS]
    now = datetime.now(TAIPEI).strftime("%Y/%m/%d %H:%M")
    data["updatedAt"] = now
    data["source"] = data.get("source") or "costco.com.tw"
    data["checkStatus"] = f"{now} 自動檢查：" + "；".join(results) + "。商品價格以人工查證資料為準。"
    # items 原樣保留，絕不清空
    DATA_FILE.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"已更新 updatedAt={now}，保留 {len(items)} 項商品。")
    for line in results:
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
