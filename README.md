# Danny Capital — Rebuilt Multi-Portfolio Equity Suite

A minimalist, Vanguard-style multi-portfolio dashboard with a persistent **left navigation rail** covering **5 rebuilt 20-stock portfolios** plus a side-by-side comparison matrix and overlap audit.

- **Live Site:** https://dineshreddymeka.github.io/danny-capital/
- **Portfolios:**
  - **GARP 20 (`DGARP20` — Recommended):** Seasoned 5Y+ NSE, `P/E ≤ 48x`, `ROIC ≥ 15%` (banks `ROA ≥ 1.2%`), Financials `≤ 25%`
  - **Comp 20 (`DCOMP20`):** Strict institutional compounders, `P/E ≤ 62x`, `ROIC ≥ 15%`, zero multi-exit flags
  - **Blend 20 (`DBLEND20`):** All-weather `9` Value + `9` GARP + `5% GOLDBEES` + `5% LIQUIDBEES`
  - **Mom 20 (`DMOM20`):** High-growth earnings acceleration, no P/E cap, up to `3` elite recent IPOs
  - **Global 20 (`DGLOB20`):** `80%` India NSE (`16`) + `20%` US leaders held in Indian MFs (`MSFT`, `GOOGL`, `NVDA`, `AVGO`) converted daily via `INR=X`
- **Data & Live Sync:**
  - `portfolios_data.json`: 7Y Yahoo Finance dividend-reinvested backtests, crash replays, crisis correlation spike, and `5×5` overlap matrix
  - `scripts/fetch_prices.py` + `.github/workflows/update-prices.yml`: updates `prices.json` for all 45 tickers (41 NSE + 4 US) every 15 minutes during NSE hours (unified total 1Y return incl. trailing 12M dividends)
  - `functions/api/dgf20.js` & `quotes.js`: Cloudflare Pages edge endpoints exposing the identical 45-ticker schema
- **Disclaimer:** Personal research tracker for educational use only — not financial or investment advice.
