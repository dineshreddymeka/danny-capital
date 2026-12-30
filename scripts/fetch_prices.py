import json, urllib.request, urllib.parse
from datetime import datetime, timezone

HOLDINGS = [
    ("GVT&D", 1), ("TDPOWERSYS", 8), ("PREMIERENE", 7),
    ("BEL", 12), ("COFORGE", 2), ("NETWEB", 1),
    ("BSE", 1), ("MCX", 1), ("GROWW", 21),
    ("ACUTAAS", 1), ("AJANTPHARM", 2), ("RUBICON", 2),
    ("TVSMOTOR", 1), ("MINDACORP", 6), ("SJS", 2),
    ("TITAN", 1), ("KALYANKJIL", 7), ("INDHOTEL", 6),
    ("ADANIPOWER", 26), ("ACE", 4),
]
BENCHMARKS = [
    ("NIFTY50", "^NSEI", "Nifty 50"),
    ("NIFTY500", "^CRSLDX", "Nifty 500"),
    ("NIFTYBANK", "^NSEBANK", "Nifty Bank"),
    ("SENSEX", "^BSESN", "Sensex"),
]

def fetch_raw(yahoo_sym, rng="1y", interval="1d", events=False):
    ev = "&events=div" if events else ""
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(yahoo_sym)}?range={rng}&interval={interval}{ev}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data["chart"]["result"][0]

def summarize(res, include_divs=False):
    meta = res["meta"]
    ts = res.get("timestamp", [])
    raw_closes = res["indicators"]["quote"][0].get("close", [])
    pairs = [(t, float(c)) for t, c in zip(ts, raw_closes) if c is not None]
    closes = [c for _, c in pairs]
    price = float(meta["regularMarketPrice"])
    prev = closes[-2] if len(closes) >= 2 else float(meta.get("previousClose") or price)
    first_1y = closes[0] if closes else price
    chg = round(price - prev, 2)
    chg_pct = round((chg / prev * 100.0), 2) if prev else 0.0
    ret_1y_price = round(((price - first_1y) / first_1y * 100.0), 2) if first_1y else 0.0
    summary = {
        "ltp": round(price, 2),
        "prevClose": round(prev, 2),
        "change": chg,
        "changePct": chg_pct,
        "price1yAgo": round(first_1y, 2),
        "return1yPricePct": ret_1y_price,
        "return1yPct": ret_1y_price,
        "dayHigh": round(float(meta.get("regularMarketDayHigh") or price), 2),
        "dayLow": round(float(meta.get("regularMarketDayLow") or price), 2),
        "high52": round(float(meta.get("fiftyTwoWeekHigh") or price), 2),
        "low52": round(float(meta.get("fiftyTwoWeekLow") or price), 2),
        "volume": int(meta.get("regularMarketVolume") or 0),
        "marketTime": int(meta.get("regularMarketTime") or 0),
    }
    if include_divs:
        cutoff = int(datetime.now(timezone.utc).timestamp()) - 365 * 86400
        divs = res.get("events", {}).get("dividends", {}) or {}
        div1y = round(sum(float(v.get("amount") or 0) for v in divs.values() if int(v.get("date") or 0) >= cutoff), 2)
        summary["div1y"] = div1y
        summary["divYieldPct"] = round((div1y / price * 100.0), 2) if price else 0.0
        # Total return (price + trailing 12M cash dividends) — matches /api/dgf20 & /api/quotes
        summary["return1yPct"] = round(((price + div1y - first_1y) / first_1y * 100.0), 2) if first_1y else 0.0
    return summary, pairs

quotes = {}
series_map = {}
for sym, qty in HOLDINGS:
    try:
        res = fetch_raw(f"{sym}.NS", events=True)
        s, pairs = summarize(res, include_divs=True)
        quotes[sym] = s
        series_map[sym] = (qty, {datetime.fromtimestamp(t, tz=timezone.utc).strftime("%Y-%m-%d"): c for t, c in pairs})
    except Exception as e:
        print(f"WARN {sym}: {e}")

benchmarks = {}
bench_series = {}
for key, ysym, label in BENCHMARKS:
    try:
        res = fetch_raw(ysym)
        b, pairs = summarize(res)
        b["name"] = label
        benchmarks[key] = b
        bench_series[key] = {datetime.fromtimestamp(t, tz=timezone.utc).strftime("%Y-%m-%d"): c for t, c in pairs}
    except Exception as e:
        print(f"WARN {key}: {e}")

# Build aligned 1Y portfolio value curve (sample down to ~130 points for compact JSON)
all_dates = sorted(set.intersection(*(set(d.keys()) for _, d in series_map.values()))) if series_map else []
# Downsample keeping last point
step = max(1, len(all_dates) // 130)
sampled_dates = all_dates[::step]
if all_dates and sampled_dates[-1] != all_dates[-1]:
    sampled_dates.append(all_dates[-1])

port_vals = []
for dt in sampled_dates:
    val = sum(qty * d[dt] for qty, d in series_map.values())
    port_vals.append(round(val, 2))

b_curves = {}
for key, dmap in bench_series.items():
    vals = []
    last = None
    for dt in sampled_dates:
        v = dmap.get(dt, last)
        if v is not None:
            last = v
        vals.append(round(v, 2) if v is not None else None)
    b_curves[key] = vals

fx = None
try:
    fx_res = fetch_raw("INR=X")
    fx_meta = fx_res["meta"]
    fx_closes = [float(c) for c in fx_res["indicators"]["quote"][0].get("close", []) if c is not None]
    fx_now = float(fx_meta["regularMarketPrice"])
    fx_1y = fx_closes[0] if fx_closes else fx_now
    fx = {
        "pair": "USD/INR",
        "rate": round(fx_now, 2),
        "rate1yAgo": round(fx_1y, 2),
        "usdChangePct": round((fx_now - fx_1y) / fx_1y * 100.0, 2) if fx_1y else 0.0,
        "depPct": round((1.0 - (fx_1y / fx_now)) * 100.0, 2) if fx_now else 0.0,
    }
except Exception as e:
    print(f"WARN FX: {e}")

out = {
    "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "currency": "INR",
    "exchange": "NSE",
    "quotes": quotes,
    "benchmarks": benchmarks,
    "fx": fx,
    "history1y": {
        "dates": sampled_dates,
        "portfolio": port_vals,
        "benchmarks": b_curves,
    },
}

with open("prices.json", "w", encoding="utf-8") as f:
    json.dump(out, f, separators=(",", ":"))

print(f"Wrote prices.json: {len(quotes)} stocks, {len(benchmarks)} benchmarks, {len(sampled_dates)} 1Y pts")
