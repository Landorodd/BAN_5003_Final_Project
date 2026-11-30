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
