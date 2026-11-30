# Olist Freight Value Modeling & Shipping Cost Analysis

## 1. Summary
This project looks at what makes shipping cost more or less on Olist, to help **Rafael Lima, Director of Logistics & Operations**, decide how to lower shipping costs. We used **112,624 order items** from the Olist database and built a multiple linear regression model to predict the shipping cost (`freight_value`) of each item. The model uses product weight, package size (volume), item price, product category, and whether the seller and customer are in the same state. **Our main finding: when the seller and the customer are in the same state, shipping costs about R$9.76 less per item.** Bigger packages and more expensive items also cost more to ship, and the cost of extra weight is different for each product category. When we tested the model on data it had not seen before, it explained about **55%** of the differences in shipping cost (**Test R² = 0.555**), and its predictions were off by about **R$11.08** on average (**Test RMSE**). We used a random seed of 42 so anyone can get the same results. 

---

## 2. Install
Clone the repository and set up a clean virtual environment:

```bash
git clone [https://github.com/Landorodd/BAN_5003_Final_Project.git](https://github.com/Landorodd/BAN_5003_Final_Project.git)
cd BAN_5003_Final_Project
python -m venv venv

# Activate on Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# Activate on macOS / Linux / Codespaces:
# source venv/bin/activate

pip install -r requirements.txt
```

## 3. Data Load
All data comes from the Olist PostgreSQL database. The SQL queries are saved in the `sql/` folder:

- `sql/shipping_cost_data.sql` – the main query. It joins `order_items`, `products`, `orders`, `customers`, and `sellers` and keeps items with valid weight and size. It returns **112,624 rows**.
- `sql/data_quality_checks.sql` – checks we ran to count rows and find missing values.

The Python script reads `sql/shipping_cost_data.sql` directly. There are two ways to load the data:

**Option A – From your own Olist database:** set a `DB_URI` environment variable before running the script, for example:

```bash
# macOS / Linux
export DB_URI="postgresql+psycopg2://USER:PASSWORD@localhost:5432/DBNAME"
# Windows (PowerShell)
$env:DB_URI="postgresql+psycopg2://USER:PASSWORD@localhost:5432/DBNAME"
```

**Option B – No database needed:** if `DB_URI` is not set, the script automatically loads `data/shipping_cost_data.csv`. This is the saved result of the same SQL query.

---

## 4. Run the Analysis
With the virtual environment active, run this one script from the project folder:

```bash
python notebooks/01_ols_freight_regression.py
```

The script does everything in order: loads the data, cleans it, creates new variables (weight in kg, package volume, same-state flag, grouped categories), splits the data 80% train / 20% test, fits the OLS model, and saves all tables and charts to `outputs/`. The random seed is 42, so the results are the same every time.

---

## 5. Where Results Live
| Result in our write-up | File |
|---|---|
| Test R² = 0.555, Adjusted R² = 0.554, Test RMSE = R$11.08, train/test row counts | `outputs/model_performance_metrics.csv` |
| Same-state effect (−R$9.76 per item) and all other coefficients | `outputs/ols_coefficients.csv` |
| Full regression output from statsmodels | `outputs/ols_model_summary.txt` |
| Chart of the main cost drivers | `outputs/fig1_core_coefficients.png` |
| Predicted vs. actual freight chart | `outputs/fig2_predicted_vs_actual.png` |
| Average freight and freight as % of price by category | `outputs/category_freight_summary.csv` |
| Top 10 categories by average freight (chart) | `outputs/fig3_top10_category_freight.png` |
| AI prompt, response, and our edits | `ai/prompts/2026-11-29_shipping_guidelines.md` |
