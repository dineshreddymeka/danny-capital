import json, urllib.request, urllib.parse
from datetime import datetime, timezone

SYMBOLS = [
    "HDFCBANK", "ICICIBANK", "POWERGRID", "ITC", "HCLTECH",
    "KOTAKBANK", "BAJAJHLDNG", "M&M", "COALINDIA", "INFY",
    "AXISBANK", "BHARTIARTL", "SBILIFE", "SBIN", "CIPLA"
]
BENCHMARKS = [
    ("NIFTY50", "^NSEI", "Nifty 50"),
    ("NIFTY500", "^CRSLDX", "Nifty 500"),
    ("NIFTYBANK", "^NSEBANK", "Nifty Bank"),
]

def fetch_one(yahoo_sym):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(yahoo_sym)}?range=1y&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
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
    return {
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

quotes = {}
for sym in SYMBOLS:
    try:
        quotes[sym] = fetch_one(f"{sym}.NS")
    except Exception as e:
        print(f"WARN {sym}: {e}")

benchmarks = {}
for key, ysym, label in BENCHMARKS:
    try:
        b = fetch_one(ysym)
        b["name"] = label
        benchmarks[key] = b
    except Exception as e:
        print(f"WARN {key}: {e}")

out = {
    "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "currency": "INR",
    "exchange": "NSE",
    "quotes": quotes,
    "benchmarks": benchmarks,
}

with open("prices.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)

print(f"Wrote prices.json: {len(quotes)} stocks, {len(benchmarks)} benchmarks")
