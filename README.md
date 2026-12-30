# Danny Capital — The Indian Compounder Engine (`DCOMP12`)

A zero-hindsight Indian Compounder Command Center with a persistent **left navigation rail** (`#overview`, `#holdings`, `#walkforward`, `#engines`, `#risk`), built on 12-year audited Screener.in financials (`FY15–FY26`) and 10-year dividend-reinvested Yahoo Finance price histories across 206 institutional NSE stocks.

- **Live Site:** https://dineshreddymeka.github.io/danny-capital/
- **Core Philosophy (No Arbitrary 20-Stock Quota):**
  - Instead of padding to a fixed 20-stock count, every candidate must simultaneously clear **5 Economic Engines**:
    1. **Cycle-Proof Moat & Incremental ROIIC:** `5Y Median ROCE ≥ 18%`, `5Y Minimum ROCE ≥ 10%` (even in crises), `Incremental ROIIC ≥ 14%` (Lenders: `3Y ROA ≥ 1.60%`, `ROE ≥ 15%`).
    2. **Cash Conversion & Non-Dilution:** `5Y Cumulative CFO/PAT ≥ 58%` (`≥ 3/5` positive CFO years) and `5Y split-adjusted share dilution ≤ 7.5%`.
    3. **Active Multi-Horizon Compounding:** `3Y Revenue CAGR ≥ 8.5%`, `3Y Profit CAGR ≥ 10.0%`, `5Y Revenue CAGR ≥ 6.5%`, and non-commodity cyclical peak-margin guard.
    4. **Self-Valuation Anchoring & FCF Yield:** `P/E ≤ 54x`, `0.56x–1.32x` of the stock's own 5Y historical median P/E (rejecting both `>1.32x` BAAP/narrative bubbles and `<0.56x` falling-knife value traps), and `1Y trend ≥ −25%`.
    5. **Smart-Money Persistence & Quarterly Health:** `≥ 5` MFs holding, equity scheme exits `≤ 2` (`≤ 12%`), `5Q MF Δ ≥ −2.5%`, and no consecutive negative YoY profit quarters.
  - **Natural Qualifying Portfolio Today (`DCOMP12`, `N = 12`):** `BAJFINANCE`, `HDFCAMC`, `HEROMOTOCO`, `VBL`, `ABBOTINDIA`, `CHOLAFIN`, `OFSS`, `BAJAJ-AUTO`, `APARINDS`, `EICHERMOT`, `BEL`, `AJANTPHARM` (`Financials 27.8% ≤ 30% cap`, zero commodity cyclicals or holdcos).
- **Out-of-Sample Walk-Forward Proof (`Dec 2021 → Dec 2026`):**
  - Freezing time at `2021-12-30` using *only* `FY16–FY21` statements and `Dec 2021` prices (`N = 10` qualifying stocks) delivered **`+19.93%/yr`** untouched 2022–2026 forward CAGR (`+14.22%/yr` Real INR, `α +12.16%/yr`, `69.2%` down-market capture, `7/10` beating Nifty 50) versus **`+8.16%/yr`** for Nifty 50 and **`+2.75%/yr`** (`−2.14%/yr` Real INR) for 2021 overvalued quality traps.
- **Data & Live Sync:**
  - `compounder_data.json`: Today's natural-count portfolio scorecard, 1Y/3Y/5Y dividend-reinvested curves, 4 historical Nifty crash replays, FY26 rejected traps, and the Dec 2021 → Dec 2026 walk-forward proof.
  - `scripts/fetch_prices.py` + `.github/workflows/update-prices.yml`: updates `prices.json` every 15 minutes during NSE market hours (unified total 1Y return including trailing 12M cash dividends).
  - `functions/api/dgf20.js` & `quotes.js`: Cloudflare Pages edge endpoints exposing the identical live NSE + FX + Nifty 50 schema.
- **Disclaimer:** Personal research program for educational use only — not financial or investment advice.
