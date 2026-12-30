# Danny Capital — Danny Growth Fund (DGF20)

A minimalist, equal-weight **20-stock Indian growth portfolio** tracker blending 16 seasoned 5Y+ NSE compounders with 4 recent high-quality listings across 7 themes.

- **Live Site:** https://dineshreddymeka.github.io/danny-capital/
- **Auto Price Sync:** `.github/workflows/update-prices.yml` runs `scripts/fetch_prices.py` every 15 minutes during NSE market hours (Mon–Fri) and commits updated `prices.json` (total 1Y returns include trailing 12M cash dividends).
- **Live Edge Endpoints:** Cloudflare Pages Functions at `functions/api/dgf20.js` and `functions/api/quotes.js` expose the same JSON schema as `prices.json` (`return1yPricePct`, total `return1yPct`, `div1y`, `divYieldPct`, `fx`, `NIFTY50`).
- **Disclaimer:** Personal research tracker for educational use only — not financial or investment advice.
