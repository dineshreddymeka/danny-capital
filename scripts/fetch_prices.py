import json, urllib.request
from datetime import datetime, timezone

SYMBOLS = [
    "HDFCBANK", "ICICIBANK", "POWERGRID", "ITC", "HCLTECH",
    "KOTAKBANK", "BAJAJHLDNG", "M&M", "COALINDIA", "INFY",
    "AXISBANK", "BHARTIARTL", "SBILIFE", "SBIN", "CIPLA"
]

quotes = {}
for sym in SYMBOLS:
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}.NS?range=1d&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        meta = data["chart"]["result"][0]["meta"]
        price = float(meta["regularMarketPrice"])
        prev = float(meta.get("chartPreviousClose") or meta.get("previousClose") or price)
        chg = round(price - prev, 2)
        chg_pct = round((chg / prev * 100.0), 2) if prev else 0.0
        quotes[sym] = {
            "ltp": round(price, 2),
            "prevClose": round(prev, 2),
            "change": chg,
            "changePct": chg_pct,
            "high52": round(float(meta.get("fiftyTwoWeekHigh") or price), 2),
            "low52": round(float(meta.get("fiftyTwoWeekLow") or price), 2),
            "dayHigh": round(float(meta.get("regularMarketDayHigh") or price), 2),
            "dayLow": round(float(meta.get("regularMarketDayLow") or price), 2),
            "marketTime": int(meta.get("regularMarketTime") or 0),
        }
    except Exception as e:
        print(f"WARN {sym}: {e}")

out = {
    "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "currency": "INR",
    "exchange": "NSE",
    "quotes": quotes,
}

with open("prices.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)

print(f"Wrote prices.json with {len(quotes)}/{len(SYMBOLS)} NSE stocks")
