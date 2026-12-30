// Unified live feed for Danny Capital 9-Skill Dual Engine (DCOMP + DVYG = 20 unique NSE tickers + FX + Nifty 50).
const NSE_TICKERS = [
  "ABBOTINDIA", "AJANTPHARM", "BAJAJ-AUTO", "BAJFINANCE", "CAMS",
  "COALINDIA", "EICHERMOT", "HCLTECH", "HDFCAMC", "HEROMOTOCO",
  "INDUSTOWER", "INFY", "ITC", "MAHABANK", "NATIONALUM",
  "NTPC", "OFSS", "POWERGRID", "TCS", "VBL"
];
const US_TICKERS = [];

async function fetchYahoo(sym, includeDivs = false) {
  const ev = includeDivs ? "&events=div" : "";
  const url = `https://query1.finance.yahoo.com/v8/finance/chart/${encodeURIComponent(sym)}?range=1y&interval=1d${ev}`;
  const resp = await fetch(url, {
    headers: { "User-Agent": "Mozilla/5.0" },
    cf: { cacheTtl: 60, cacheEverything: true }
  });
  if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
  const data = await resp.json();
  const res = data?.chart?.result?.[0];
  if (!res) throw new Error("Empty result");
  const meta = res.meta || {};
  const rawCloses = (res.indicators?.quote?.[0]?.close || []).filter((c) => c != null);
  const price = Number(meta.regularMarketPrice ?? rawCloses[rawCloses.length - 1] ?? 0);
  const prev = rawCloses.length >= 2 ? Number(rawCloses[rawCloses.length - 2]) : Number(meta.previousClose ?? price);
  const first1y = rawCloses.length ? Number(rawCloses[0]) : price;
  const chg = +(price - prev).toFixed(2);
  const chgPct = prev ? +((chg / prev) * 100).toFixed(2) : 0;
  let div1y = 0;
  if (includeDivs && res.events?.dividends) {
    const cutoff = Math.floor(Date.now() / 1000) - 365 * 86400;
    for (const v of Object.values(res.events.dividends)) {
      if ((v.date || 0) >= cutoff) div1y += Number(v.amount || 0);
    }
    div1y = +div1y.toFixed(2);
  }
  const ret1yPrice = first1y ? +(((price - first1y) / first1y) * 100).toFixed(2) : 0;
  const ret1y = first1y ? +(((price + div1y - first1y) / first1y) * 100).toFixed(2) : 0;
  return {
    ltp: +price.toFixed(2),
    prevClose: +prev.toFixed(2),
    change: chg,
    changePct: chgPct,
    price1yAgo: +first1y.toFixed(2),
    return1yPricePct: ret1yPrice,
    return1yPct: ret1y,
    div1y,
    divYieldPct: price ? +((div1y / price) * 100).toFixed(2) : 0,
    currency: meta.currency || "INR",
    marketTime: Number(meta.regularMarketTime || 0)
  };
}

export async function onRequestGet() {
  const quotes = {};
  const tasks = [
    ...NSE_TICKERS.map(async (tk) => { try { quotes[tk] = await fetchYahoo(`${tk}.NS`, true); } catch (_) {} }),
    ...US_TICKERS.map(async (tk) => { try { quotes[tk] = await fetchYahoo(tk, true); } catch (_) {} })
  ];
  let fx = null;
  let nifty = null;
  tasks.push((async () => {
    try {
      const f = await fetchYahoo("INR=X", false);
      fx = {
        pair: "USD/INR",
        rate: f.ltp,
        rate1yAgo: f.price1yAgo,
        usdChangePct: f.price1yAgo ? +(((f.ltp - f.price1yAgo) / f.price1yAgo) * 100).toFixed(2) : 0,
        depPct: f.ltp ? +((1 - (f.price1yAgo / f.ltp)) * 100).toFixed(2) : 0
      };
    } catch (_) {}
  })());
  tasks.push((async () => {
    try { nifty = await fetchYahoo("^NSEI", false); } catch (_) {}
  })());
  await Promise.all(tasks);

  return new Response(
    JSON.stringify({
      updatedAt: new Date().toISOString(),
      source: "cloudflare-live",
      currency: "INR",
      exchange: "NSE",
      quotes,
      fx,
      benchmarks: nifty ? { NIFTY50: nifty } : {}
    }),
    {
      headers: {
        "Content-Type": "application/json; charset=utf-8",
        "Cache-Control": "public, max-age=60",
        "Access-Control-Allow-Origin": "*"
      }
    }
  );
}
