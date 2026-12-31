# Danny Investment Funds — `DGRW` & `DDGF`

A zero-hindsight, unconstrained Indian equity research site using clear **Danny + Vanguard Fund Profile** naming across two distinct strategies (never padded to fixed 12- or 20-stock quotas):

- **Live Site:** https://dineshreddymeka.github.io/danny-capital/
- **Danny Funds (Left Sidebar Switcher):**
  1. **`Danny Growth Fund` (`DGRW`, 10 Holdings):** Long-term capital appreciation from profitable, low-debt Indian industry leaders anchored to their **9-year historical median P/E (`0.56x–1.32x`)** (`Portfolio P/E 29.2x`, `99.8%` 5-year cash-flow conversion, `1.94%` dividend yield, `2021–2026` out-of-sample return **`+19.69%/yr`** vs Nifty 50 `+8.16%/yr`).
  2. **`Danny Dividend Growth Fund` (`DDGF`, 11 Holdings):** Rising annual cash dividends and capital appreciation from cash-rich Indian market leaders (`NALCO`, `Coal India`, `Infosys`, `Hero MotoCorp`, `ITC`, `TCS`, `Bank of Maharashtra`, `Oracle Financial`, `HCL Technologies`, `NTPC`, `Power Grid Corp`) combining **`4.28%` verified dividend yield (`4.43%` w/ buybacks)**, **`5/5` consecutive dividend-paying years + positive 5-year dividend growth**, **`12.0x` Portfolio P/E**, **`124.3%` 5-year cash-flow conversion**, and **self-funded balance sheets** (`2021–2026` out-of-sample return **`+17.17%/yr`**, `6/7` beating Nifty 50).
- **Fund Profile Tabs (Left Navigation Rail):**
  - `Overview` · `Portfolio & Holdings` · `Performance & Proof` · `Strategy & Selection` · `Risk & Stress Tests`
- **Data & Live Sync:**
  - `compounder_data.json`: Dual-fund holdings with plain company display names, sector allocations, 9-pillar scores, 6-year `₹/share` dividend histories, 1Y/3Y/5Y dividend-reinvested curves, 4 historical Nifty crash replays, excluded FY26 stocks, and `Dec 2021 → Dec 2026` out-of-sample proofs.
  - `scripts/fetch_prices.py` + `.github/workflows/update-prices.yml`: updates `prices.json` for all 19 unique NSE tickers every 15 minutes during NSE market hours.
  - `functions/api/dgf20.js` & `quotes.js`: Cloudflare Pages edge endpoints exposing the identical live NSE + FX + Nifty 50 schema.
- **Disclaimer:** Personal research program for educational use only — not financial or investment advice.
