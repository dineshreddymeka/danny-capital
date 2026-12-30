import json, urllib.request, urllib.parse
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "compounder_data.json"

BENCHMARKS = [
    ("NIFTY50", "^NSEI", "Nifty 50"),
    ("NIFTY500", "^CRSLDX", "Nifty 500"),
    ("NIFTYBANK", "^NSEBANK", "Nifty Bank"),
    ("SENSEX", "^BSESN", "Sensex"),
]


def load_tickers():
    """Collect unique (ticker, market) pairs across all portfolios in compounder_data.json."""
    bundle = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    pairs = {}
    ports = bundle.get("portfolios", {"compounder": bundle})
    for p in ports.values():
        for h in p.get("holdings", []):
            tk = h.get("ticker") or h.get("Ticker")
            if tk:
                pairs[tk] = h.get("market") or h.get("Market") or "IN"
    return sorted(pairs.items())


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
        "currency": meta.get("currency", "INR"),
        "marketTime": int(meta.get("regularMarketTime") or 0),
    }
    if include_divs:
        cutoff = int(datetime.now(timezone.utc).timestamp()) - 365 * 86400
        divs = res.get("events", {}).get("dividends", {}) or {}
        div1y = round(sum(float(v.get("amount") or 0) for v in divs.values() if int(v.get("date") or 0) >= cutoff), 2)
        summary["div1y"] = div1y
        summary["divYieldPct"] = round((div1y / price * 100.0), 2) if price else 0.0
        # Unified total return (price + trailing 12M cash dividends) — matches /api/dgf20 & /api/quotes
        summary["return1yPct"] = round(((price + div1y - first_1y) / first_1y * 100.0), 2) if first_1y else 0.0
    return summary


def main():
    tickers = load_tickers()
    quotes = {}
    for tk, mkt in tickers:
        ysym = tk if mkt == "US" else f"{tk}.NS"
        try:
            quotes[tk] = summarize(fetch_raw(ysym, events=True), include_divs=True)
        except Exception as e:
            print(f"WARN {tk} ({ysym}): {e}")

    benchmarks = {}
    for key, ysym, label in BENCHMARKS:
        try:
            b = summarize(fetch_raw(ysym))
            b["name"] = label
            benchmarks[key] = b
        except Exception as e:
            print(f"WARN {key}: {e}")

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
        "source": "github-actions-unified",
        "currency": "INR",
        "exchange": "NSE",
        "quotes": quotes,
        "benchmarks": benchmarks,
        "fx": fx,
    }

    out_path = ROOT / "prices.json"
    out_path.write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8")
    print(f"Wrote {out_path}: {len(quotes)} stocks, {len(benchmarks)} benchmarks")


if __name__ == "__main__":
    main()
