import json, urllib.request
from datetime import datetime, timezone

SYMBOLS = [
    "HDFCBANK", "ICICIBANK", "POWERGRID", "ITC", "HCLTECH",
    "KOTAKBANK", "BAJAJHLDNG", "M&M", "COALINDIA", "INFY",
    "AXISBANK", "BHARTIARTL", "SBILIFE", "SBIN", "CIPLA"
]

quotes = {}
for sym in SYMBOLS:
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}.NS?range=1y&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        res = data["chart"]["result"][0]
        meta = res["meta"]
        closes = [c for c in res["indicators"]["quote"][0].get("close", []) if c is not None]
        price = float(meta["regularMarketPrice"])
        prev = float(closes[-2]) if len(closes) >= 2 else float(meta.get("previousClose") or price)
        first_1y = float(closes[0]) if closes else price
        chg = round(price - prev, 2)
        chg_pct = round((chg / prev * 100.0), 2) if prev else 0.0
        ret_1y = round(((price - first_1y) / first_1y * 100.0), 2) if first_1y else 0.0
        quotes[sym] = {
            "ltp": round(price, 2),
            "prevClose": round(prev, 2),
            "change": chg,
            "changePct": chg_pct,
            "price1yAgo": round(first_1y, 2),
            "return1yPct": ret_1y,
            "high52": round(float(meta.get("fiftyTwoWeekHigh") or price), 2),
            "low52": round(float(meta.get("fiftyTwoWeekLow") or price), 2),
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

for s, q in quotes.items():
    print(f"{s:11s} LTP={q['ltp']:9.2f} | 1D={q['changePct']:+6.2f}% | 1Y={q['return1yPct']:+6.2f}% (1Y ago {q['price1yAgo']:.2f})")
