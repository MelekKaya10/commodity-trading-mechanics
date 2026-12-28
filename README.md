# Commodity Trading Mechanics

**How does a commodity trader create value?** By transforming a commodity in three ways:

| Dimension | Question | Notebook |
|---|---|---|
| **Form** | Why does diesel trade at a premium to crude, and how does a refiner lock its margin? | `01_refining_margins_diesel.ipynb` |
| **Space** | When does a freight-adjusted crude arbitrage open between the US, Europe and Asia? | `02_freight_oil_arbitrage.ipynb` |
| **Space** | Copper: can a physical COMEX–LME arbitrage pay once freight, financing and tariffs are included? | `03_copper_comex_lme_arbitrage.ipynb` |
| **Time** | What is a European gas storage capacity worth when summer–winter spreads collapse? | `04_gas_storage_value.ipynb` |

Each notebook starts from a current market question, explains the mechanism, computes the P&L in Python with public data, and ends with scenarios for 2027 and my takeaways.

## Key findings (data to 28 December 2026)

- **Form – refining:** the diesel crack (~46 USD/bbl over Brent) sits in the top 12% of its history while gasoline cracks are close to normal: the tightness is in middle distillates.
- **Space – crude freight:** Brent–WTI (~7.8 USD/bbl) keeps the US → Europe arbitrage open up to ~6 USD/bbl of freight; a hedge cuts the worst-case cargo loss from ~19 M USD to ~4 M USD.
- **Space – copper:** the 2026 COMEX premium has unwound; a 15% US tariff would lift the import breakeven from ~275 USD/t to ~2,200 USD/t, widening the no-arbitrage band.
- **Time – gas storage:** the summer–winter spread was negative in 5 of 9 gas years, yet storage keeps option value when the curve is flat; volatility is the main driver.

## How to run

```bash
pip install -r requirements.txt
cd notebooks
jupyter notebook
```

Data are downloaded from Yahoo Finance on first run and cached in `data/`.

## Disclaimer

Educational project based on public data. Continuous futures series are approximations of physical prices. Nothing here is investment advice.

---
Melek Kaya – MSc Financial Markets & Investments, SKEMA Business School
