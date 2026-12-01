# 🌸 Homework: Retail Demand Forecasting

You will build this project yourself, step by step. Work in `notebooks/01_forecasting.ipynb`, which already has the structure and `TODO` cells. Each mission below tells you what to do, gives hints (click to open), a **checkpoint** so you can check your answer, and a **commit message** to use.

**Time needed:** about 6 to 8 hours, spread over a week (1 mission per day is perfect).
**Why commit after every mission?** Recruiters look at commit history. Small, steady commits over several days look like real work. One giant upload looks copied.

---

## 🎯 The business brief
You are an analyst at a national retailer. The **Head of Merchandise Planning** asks:

> "How much will we sell each month over the next 12 months, and how confident are you? We need it to plan stock, staffing and our Christmas order."

**Data:** `data/retail_sales.csv`, monthly retail sales (US Census, millions of USD), January 1992 to May 2016. Columns: `ds` (month) and `y` (sales).

**Your deliverable:** a 12-month forecast with a range, which model you trust and why, and 3 recommendations.

---

## ⚙️ Mission 0: Setup (30 min)
1. Install [Git](https://git-scm.com/downloads) and Python 3.10+ (or Anaconda).
2. Clone the repo and install packages:
   ```bash
   git clone https://github.com/Kartik-Ghanshyam-Joshi/retail-demand-forecasting.git
   cd retail-demand-forecasting
   pip install -r requirements.txt
   jupyter notebook
   ```
3. Open `notebooks/01_forecasting.ipynb` and run the first cell.

✅ **Checkpoint:** the first cell prints `Setup OK`.

---

## 📥 Mission 1: Load and check the data (45 min)
Load the CSV, make `ds` a date index with monthly frequency, and check data quality.

**Tasks**
- Load with `pd.read_csv(..., parse_dates=["ds"])`
- Set `ds` as the index and call `.asfreq("MS")` (MS = month start)
- Print: number of rows, first and last month, number of missing values

<details><summary>Hint</summary>

```python
sales = pd.read_csv("../data/retail_sales.csv", parse_dates=["ds"])
sales = sales.set_index("ds")["y"].asfreq("MS")
```
`.asfreq("MS")` will create a `NaN` if any month is missing, so checking `isna().sum()` afterwards proves there are no gaps.
</details>

✅ **Checkpoint:** 293 rows, 1992-01-01 to 2016-05-01, 0 missing values.
💾 **Commit:** `Load and validate monthly retail sales data`

---

## 🔍 Mission 2: Explore the patterns (1.5 hours)
A forecast is only believable if you understand the history.

**Tasks**
1. Line chart of sales over time. Give it a title that states the insight, not just "Sales over time".
2. Decompose the series into **trend**, **seasonality** and **residual** using `seasonal_decompose(sales, model="multiplicative", period=12)`.
3. Find which month is the **peak** and which is the **lowest**, and by how much vs. an average month.
4. Spot the dip around **2008 to 2009**. What caused it? (one sentence)
5. Save both charts to `reports/figures/`.

<details><summary>Hint</summary>

`decomp.seasonal[:12]` gives the 12 monthly factors. A factor of `1.10` means that month is 10% above an average month.
</details>

✅ **Checkpoint:** December is about **16% above** an average month; January and February are about **10% below**. The 2008 to 2009 dip is the Global Financial Crisis.
💾 **Commit:** `Explore trend and seasonality`

---

## ✂️ Mission 3: Split train and test (20 min)
To prove a model works, hide the last part of the data, forecast it, then compare.

**Tasks**
- `train` = everything except the last 24 months
- `test` = the last 24 months

**Why not a random split?** In time series the future must never leak into the past. Be ready to explain this in an interview; it is a very common question.

✅ **Checkpoint:** train is 269 months (ending 2014-05), test is 24 months (2014-06 to 2016-05).
💾 **Commit:** `Create time-based train/test split`

---

## 📏 Mission 4: Build a baseline and a metric (45 min)
Every model must beat a simple baseline, or it is not worth using.

**Tasks**
1. Write a function `mape(actual, forecast)` that returns the **Mean Absolute Percentage Error** in %.
2. Build a **seasonal naive** forecast: each month equals the same month last year (repeat the last 12 months of `train` twice).
3. Calculate its MAPE on `test`.
4. Run the test cell in the notebook to check your `mape` function.

<details><summary>Hint</summary>

MAPE = average of `|actual - forecast| / actual`, times 100.
For seasonal naive: `np.tile(train[-12:].values, 2)`, then make it a Series with `index=test.index`.
</details>

✅ **Checkpoint:** seasonal naive MAPE ≈ **4.7%**.
💾 **Commit:** `Add MAPE metric and seasonal naive baseline`

---

## 🤖 Mission 5: Real forecasting models (2 hours)
Fit three models on `train`, forecast 24 months, and compare MAPE on `test`.

| Model | Code to start from |
|---|---|
| Holt-Winters (additive seasonality) | `ExponentialSmoothing(train, trend="add", seasonal="add", seasonal_periods=12).fit()` |
| Holt-Winters (multiplicative seasonality) | same, with `seasonal="mul"` |
| SARIMA | `SARIMAX(train, order=(1,1,1), seasonal_order=(0,1,1,12)).fit(disp=False)` |

Then:
- Put all four results (including the baseline) in one comparison table, sorted by MAPE
- Plot actual vs. each forecast on one chart for the test period
- Write 2 to 3 sentences: which model wins, and **why** multiplicative might suit this data (hint: does the Christmas spike get bigger as sales grow?)

✅ **Checkpoint (small differences are fine between library versions):**

| Model | MAPE |
|---|---|
| Holt-Winters multiplicative | ≈ 1.3% |
| Holt-Winters additive | ≈ 1.6% |
| SARIMA | ≈ 2.6% |
| Seasonal naive | ≈ 4.7% |

💾 **Commit:** `Compare Holt-Winters and SARIMA against baseline`

---

## 🔮 Mission 6: Forecast the next 12 months (1 hour)
1. **Refit the best model on ALL the data** (train + test). Why? More data, and the most recent months matter most.
2. Forecast 12 months ahead (June 2016 to May 2017).
3. Add a **range**: a simple, honest approach is ± your test MAPE (e.g. forecast × 0.987 to × 1.013). Bonus: use SARIMA's `get_forecast(12).conf_int()` for a statistical interval.
4. Chart the last 3 years of history plus the forecast and shaded range.
5. Save the forecast table to `reports/forecast_next_12_months.csv`.

✅ **Checkpoint:** December 2016 is the highest forecast month, and total forecast sales are a few % higher than the previous 12 months (recent growth was about 2.7% a year).
💾 **Commit:** `Produce 12-month forecast with uncertainty range`

---

## 💼 Mission 7: Business recommendations and README (1 hour)
This is the part that gets you hired. Fill in the **"Results"** sections of `README.md`:

1. **Headline** (one sentence a manager would care about), e.g. *"Our model forecasts sales within about 1.3% on unseen data, 3.5x more accurate than last year's pattern"*.
2. **Key findings**: seasonality, trend, model accuracy.
3. **3 recommendations** for stock, staffing and the Christmas order. Example angle: *"Place the Christmas order based on a December forecast of $X, holding safety stock for the upper range"*.
4. **Limitations**: e.g. monthly totals only (no product or store detail), US data, no promotions or prices.
5. Put your 2 best charts in the README.

💾 **Commit:** `Add results, recommendations and charts to README`

---

## ⭐ Stretch goals (pick any, they make you stand out)
- **Australian data:** redo the forecast with ABS Retail Trade data ([abs.gov.au](https://www.abs.gov.au/statistics/industry/retail-and-wholesale-trade/retail-trade-australia)). Note that Australia's Christmas peak is also in December, but our seasons are reversed.
- **Prophet:** try `pip install prophet` and compare.
- **Power BI:** load `forecast_next_12_months.csv` into Power BI, build a one-page dashboard, and add a screenshot to the README.
- **Your roastery angle:** write a short section on how you would forecast weekly bean demand at a Melbourne roastery (what data, what seasonality, what decisions it drives).

---

## 🆘 Stuck?
- Re-read the hint, then search the exact error message.
- Paste your error and code into Claude and ask for a **hint, not the answer**.
- Off by a small amount from a checkpoint? That is usually fine (library versions). Off by a lot? Check your train/test split first.
