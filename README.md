# Olist Freight Value Modeling & Shipping Cost Analysis

## 1. Summary
Multiple Linear Regression (OLS) analysis on Olist item-level `freight_value` across **112,625** valid order items (achieving a held-out **Test $R^2 = 0.5552$**, Adjusted $R^2 = 0.5539$, and **Test $\text{RMSE} = \text{R\$ } 11.08$**) to quantify key shipping cost drivers and support pricing and logistics recommendations for **Rafael Lima, Director of Logistics & Operations at Olist**.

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
