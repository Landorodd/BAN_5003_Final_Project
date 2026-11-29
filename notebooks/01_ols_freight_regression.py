import os
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.formula.api as smf
from sqlalchemy import create_engine
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, root_mean_squared_error

# 1. REPRODUCIBILITY & PATHS (Stage 2 Rubric Requirement 1 & 3)
np.random.seed(42)
RANDOM_STATE = 42

PROJECT_ROOT = Path(__file__).resolve().parents[1] if "__file__" in globals() else Path("..").resolve()
SQL_DIR = PROJECT_ROOT / "sql"
OUTPUT_DIR = PROJECT_ROOT / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# 2. LOAD DATA FROM PARTNER'S .SQL FILE (Requirement 2: No hardcoded SQL)
sql_path = SQL_DIR / "shipping_cost_data.sql"
assert sql_path.exists(), f"SQL file not found: {sql_path}"
print(f"Loading SQL query from: {sql_path.name}")

query = sql_path.read_text(encoding="utf-8")

# Connect via environment
db_uri = os.getenv("DB_URI")
if db_uri:
    engine = create_engine(db_uri)
    df = pd.read_sql_query(query, engine)
else:
    # Fallback
    csv_fallback = PROJECT_ROOT / "data" / "shipping_cost_data.csv"
    df = pd.read_csv(csv_fallback)
# 3. DATA CLEANING & FEATURE ENGINEERING
df = df.dropna(subset=[
    "freight_value", "product_weight_g", "product_length_cm",
    "product_height_cm", "product_width_cm", "price"
]).copy()

df["product_category_name"] = df["product_category_name"].fillna("unknown")
df["product_weight_kg"] = df["product_weight_g"] / 1000.0
df["product_volume_cm3"] = (
    df["product_length_cm"] * df["product_height_cm"] * df["product_width_cm"]
)
df["same_state"] = (df["seller_state"] == df["customer_state"]).astype(int)

# Group rare categories (< 500 items) into 'other' to keep OLS matrix clean and prevent overfitting
top_cats = df["product_category_name"].value_counts()
valid_cats = top_cats[top_cats >= 500].index
df["category_grouped"] = np.where(
    df["product_category_name"].isin(valid_cats),
    df["product_category_name"],
    "other"
)

# 4. 80/20 TRAIN / TEST SPLIT (Stage 1 Charter Section 4)
train_df, test_df = train_test_split(
    df, test_size=0.20, random_state=RANDOM_STATE
)
print(f"Train rows: {len(train_df):,} | Test rows: {len(test_df):,}")

# 5. FIT MULTIPLE LINEAR REGRESSION (OLS) WITH CATEGORY DUMMIES & INTERACTIONS
formula = (
    "freight_value ~ product_weight_kg + product_volume_cm3 + price "
    "+ same_state + C(category_grouped) + product_weight_kg:C(category_grouped)"
)
ols_model = smf.ols(formula=formula, data=train_df).fit()

# Save full statsmodels summary to outputs/
(OUTPUT_DIR / "ols_model_summary.txt").write_text(ols_model.summary().as_text())

# 6. EVALUATE ON HELD-OUT TEST SET (R², Adjusted R², RMSE)
test_preds = ols_model.predict(test_df)
test_r2 = r2_score(test_df["freight_value"], test_preds)
n_test = len(test_df)
p_predictors = int(ols_model.df_model)
test_adj_r2 = 1 - (1 - test_r2) * (n_test - 1) / (n_test - p_predictors - 1)
test_rmse = root_mean_squared_error(test_df["freight_value"], test_preds)

metrics_df = pd.DataFrame({
    "metric": ["Train_R2", "Train_Adj_R2", "Test_R2", "Test_Adj_R2", "Test_RMSE_BRL", "N_Train", "N_Test"],
    "value": [
        round(ols_model.rsquared, 4),
        round(ols_model.rsquared_adj, 4),
        round(test_r2, 4),
        round(test_adj_r2, 4),
        round(test_rmse, 4),
        len(train_df),
        n_test
    ]
})
metrics_df.to_csv(OUTPUT_DIR / "model_performance_metrics.csv", index=False)
print("\n--- MODEL PERFORMANCE ---")
print(metrics_df.to_string(index=False))

# 7. EXPORT COEFFICIENTS TABLE & CHARTS TO outputs/
coef_df = pd.DataFrame({
    "term": ols_model.params.index,
    "coefficient": ols_model.params.values,
    "std_err": ols_model.bse.values,
    "p_value": ols_model.pvalues.values
}).sort_values(by="coefficient", key=abs, ascending=False)
coef_df.to_csv(OUTPUT_DIR / "ols_coefficients.csv", index=False)

# Chart 1: Core Numeric Driver Coefficients (Standardized comparison)
core_terms = ["product_weight_kg", "product_volume_cm3", "price", "same_state"]
core_coefs = coef_df[coef_df["term"].isin(core_terms)].copy()

plt.figure(figsize=(8, 4.5))
sns.barplot(data=core_coefs, x="coefficient", y="term", hue="term", palette="viridis", legend=False)
plt.axvline(0, color="black", linewidth=0.8)
plt.title("OLS Impact on Item Freight Cost (BRL per Unit Increase)")
plt.xlabel("Coefficient Estimate (R$)")
plt.ylabel("Predictor")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "fig1_core_coefficients.png", dpi=300)
plt.close()

# Chart 2: Predicted vs. Actual Freight Scatter Plot (Test Set)
plt.figure(figsize=(7, 6))
sample_idx = np.random.choice(len(test_df), size=min(5000, len(test_df)), replace=False)
plt.scatter(
    test_df["freight_value"].iloc[sample_idx],
    test_preds.iloc[sample_idx],
    alpha=0.25, s=12, color="#1f77b4"
)
max_val = min(200, test_df["freight_value"].quantile(0.99))
plt.plot([0, max_val], [0, max_val], "r--", linewidth=1.5, label="Perfect Prediction")
plt.xlim(0, max_val)
plt.ylim(0, max_val)
plt.title(f"Predicted vs. Actual Freight Value (Test R² = {test_r2:.3f}, RMSE = R${test_rmse:.2f})")
plt.xlabel("Actual Freight Value (R$)")
plt.ylabel("Predicted Freight Value (R$)")
plt.legend()
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "fig2_predicted_vs_actual.png", dpi=300)
plt.close()

# Chart 3: Top 10 Categories by Average Freight & Freight % of Price
df["freight_pct_price"] = (df["freight_value"] / df["price"]) * 100
cat_summary = (
    df.groupby("category_grouped")
    .agg(
        order_items=("freight_value", "count"),
        avg_freight_brl=("freight_value", "mean"),
        avg_price_brl=("price", "mean"),
        avg_freight_pct=("freight_pct_price", "mean")
    )
    .sort_values("avg_freight_brl", ascending=False)
    .reset_index()
)
cat_summary.to_csv(OUTPUT_DIR / "category_freight_summary.csv", index=False)

top10_cat = cat_summary.head(10)
plt.figure(figsize=(9, 5))
sns.barplot(data=top10_cat, x="avg_freight_brl", y="category_grouped", palette="magma")
plt.title("Top 10 Product Categories by Average Item Freight Cost (R$)")
plt.xlabel("Average Freight Value (R$)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "fig3_top10_category_freight.png", dpi=300)
plt.close()

print("\nAll tables and charts saved successfully to outputs/.")