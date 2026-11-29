# AI Component Prompt Capture — Seller Shipping Guidelines

- **Model Used:** Gemini
- **Date:** November 29, 2026
- **Author:** Orlando Rodriguez (Analytics & AI Modeling Lead)

## 1. Structured Prompt

### Role
You are a logistics and marketplace operations advisor assisting Olist's Director of Logistics and Operations, Rafael Lima.

### Context
Our team ran an Ordinary Least Squares (OLS) multiple linear regression on 112,625 historical Olist order items using an 80/20 train/test split (`random_state=42`) to measure what drives item-level shipping cost (`freight_value` in BRL). On the held-out test set, the model achieved an $R^2$ of 0.5552 (Adjusted $R^2$ of 0.5539) and an RMSE of R$ 11.08. The model evaluates product weight (`product_weight_kg`), dimensional volume (`product_volume_cm3`), item price (`price`), intrastate vs. interstate shipping (`same_state`), product categories, and category-by-weight interactions.

### Task
Draft three practical shipping and packaging guidelines for Olist marketplace sellers based on the variables tested in our regression model. Each guideline should connect one operational area (packaging, regional routing, or category policies) to the corresponding model variable so leadership can review options for reducing item-level shipping costs.

### Constraints
- Base every point strictly on the variables and metrics listed in the Context section.
- Do not invent or estimate dollar savings, percentages, or specific category rankings that are not provided in the prompt.
- **Refuse-If Rule:** If asked to recommend thresholds, rates, or actions for specific product categories or variables not listed in the Context section, refuse and state: "Insufficient model data provided."
- Keep the writing direct, clear, and plainspoken without filler or exaggerated language.

### Output Format
Provide a numbered list of three items. For each item, include:
1. **Focus Area**
2. **Seller Guideline** (two sentences)
3. **Model Basis** (one sentence naming the relevant model variable)

## 2. Raw Model Response

1. **Focus Area:** Seller Packaging and Box Sizing
   **Seller Guideline:** Sellers should pack items in right-sized boxes that match the product dimensions and remove unnecessary empty space. Reducing package dimensions lowers overall shipping volume without changing the weight of the product itself.
   **Model Basis:** This guideline addresses `product_volume_cm3`, which measures the effect of package dimensions on `freight_value` in the OLS model ($R^2 = 0.5552$, $\text{RMSE} = \text{R\$ } 11.08$).

2. **Focus Area:** Regional Fulfillment and Intrastate Shipping
   **Seller Guideline:** Where inventory options allow, sellers should prioritize fulfilling orders from locations within the customer's state rather than shipping across state lines. Keeping shipments intrastate avoids longer interstate transit distances that add to freight costs.
   **Model Basis:** This guideline reflects the `same_state` indicator variable, which separates intrastate orders from interstate orders in the regression.

3. **Focus Area:** Category-Specific Weight Management
   **Seller Guideline:** Sellers listing items in heavier product categories should review product and packaging weights carefully before setting shipping terms. Even small weight increases can raise shipping charges differently depending on the product category.
   **Model Basis:** This guideline is based on `product_weight_kg` and the category interaction terms (`product_weight_kg:C(category_grouped)`), which measure how weight affects `freight_value` across categories.

*(Refusal Check: Insufficient model data provided to specify individual category rankings or exact BRL savings per item.)*

## 3. Manual Edits and Verification
- Checked all cited figures against `outputs/model_performance_metrics.csv` to confirm accuracy (`N = 112,625`, `Test R² = 0.5552`, `Test Adjusted R² = 0.5539`, and `Test RMSE = R$ 11.08`).
- Verified that no unverified BRL cost savings or external benchmarks were added to the response.
- Confirmed the three focus areas match the decision levers outlined in Section 1 of the Stage 1 Project Charter (seller packaging guidelines, regional carrier/routing policies, and category-specific shipping policies), while keeping exact coefficient values and category tables in `outputs/ols_coefficients.csv` and `outputs/category_freight_summary.csv`.