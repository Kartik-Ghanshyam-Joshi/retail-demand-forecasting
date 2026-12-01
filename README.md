# Retail Demand Forecasting: how much will we sell, and how sure are we?

> 🚧 **Work in progress.** I'm building this project step by step; see [HOMEWORK.md](HOMEWORK.md) for the plan.

> **Headline:** _TODO (Mission 7): one sentence a manager would care about._

## 1. Business problem
The Head of Merchandise Planning needs a **12-month sales forecast with a confidence range** to plan stock, staffing and the Christmas order.

## 2. Data
- **Source:** US Census monthly retail sales (via the [Prophet examples](https://github.com/facebook/prophet/tree/main/examples)), millions of USD
- **Period:** January 1992 to May 2016 (293 months)

## 3. Approach
1. Load and validate the series
2. Decompose into trend, seasonality and residual
3. Time-based train/test split (last 24 months held out)
4. Seasonal naive baseline, scored with MAPE
5. Holt-Winters (additive and multiplicative) and SARIMA compared on the test period
6. Best model refit on all data, forecast 12 months with a range

## 4. Key findings
_TODO (Missions 2 and 5)_

## 5. Forecast
_TODO (Mission 6): chart and table_

## 6. Recommendations
_TODO (Mission 7)_

## 7. Limitations
_TODO (Mission 7)_

## How to run
```bash
git clone https://github.com/Kartik-Ghanshyam-Joshi/retail-demand-forecasting.git
cd retail-demand-forecasting
pip install -r requirements.txt
jupyter notebook notebooks/01_forecasting.ipynb
```

**Tools:** Python (pandas, statsmodels, matplotlib), Jupyter

---
Built by **KJay (Kartik Joshi)**, Master of Business Analytics (AI), Deakin University. [GitHub profile](https://github.com/Kartik-Ghanshyam-Joshi)
