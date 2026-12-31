# Danny Capital — 9-Skill Indian Compounder & Value-Yield Engine (`DCOMP` + `DVYG`)

A zero-hindsight, **quota-free** Indian equity research command center with a persistent **left navigation rail** covering two distinct 9-Skill strategies (never padded to fixed 12- or 20-stock quotas):

- **Live Site:** https://dineshreddymeka.github.io/danny-capital/
- **2 Quota-Free 9-Skill Strategies (Left Sidebar Switcher):**
  1. **`Danny Compounders` (`DCOMP`, Dynamic `N = 10`):** Cycle-proof high-ROIC growth compounders anchored to their **Full 9-Year Cycle Historical Median P/E (`0.56x–1.32x`)** (`Harmonic P/E 29.2x`, `99.8%` 5Y `CFO/PAT`, verified cash DY `1.94%`, `2021 → 2026` Out-of-Sample Walk-Forward **`+19.69%/yr`** vs Nifty `+8.16%/yr`).
  2. **`Value & Yield Growth` (`DVYG`, Dynamic `N = 11`):** Cash-cow dividend + growth fortresses (`NATIONALUM`, `COALINDIA`, `INFY`, `HEROMOTOCO`, `ITC`, `TCS`, `MAHABANK`, `OFSS`, `HCLTECH`, `NTPC`, `POWERGRID`) combining **verified `4.28%` cash dividend yield (`4.43%` w/ buybacks)**, **`5/5` uninterrupted dividend years + positive 5Y Dividend CAGR** (rejecting `INDUSTOWER`'s 3-year payout pause), **`12.0x` Harmonic P/E** (`0.84x` Peter Lynch PEGY, `30.1%` Chowder Number), **`124.3%` 5Y `CFO/PAT`**, and **strict `credit-check` Debt Sustainability** (eliminating debt-funded dividend traps like `VEDL`, `NHPC`, `CESC`, `GAIL`, and wholesale NBFC walls `D/E > 4x`; `2021 → 2026` Out-of-Sample Walk-Forward **`+17.17%/yr`**, `6/7` beating Nifty).
- **9 Synthesized Investing Skills (`/10` Score per Lens in Modal):**
  - `warren-buffett` / `charlie-munger` · `ben-graham` · `peter-lynch` (`PEGY`) · `aswath-damodaran` (`FCFE`) · `dividend-analysis` (`Chowder` & `Safety`) · `credit-check` (`Debt/EBITDA`, `ICR`, `5Y FCF/Div`) · `forensic-accounting` (`CFO/PAT` & `Dilution`) · `rakesh-jhunjhunwala` · `nassim-taleb` + `danny-capital-skills` (`MF Flows`).
- **Data & Live Sync:**
  - `compounder_data.json`: Dual-portfolio 9-Skill scorecards, verified 6-year `₹/share` DPS histories & streaks, 1Y/3Y/5Y dividend-reinvested curves, 4 historical Nifty crash replays, FY26 rejected traps, and `Dec 2021 → Dec 2026` walk-forward proofs.
  - `scripts/fetch_prices.py` + `.github/workflows/update-prices.yml`: updates `prices.json` for all 19 unique NSE tickers every 15 minutes during NSE market hours.
  - `functions/api/dgf20.js` & `quotes.js`: Cloudflare Pages edge endpoints exposing the identical live NSE + FX + Nifty 50 schema.
- **Disclaimer:** Personal research program for educational use only — not financial or investment advice.
