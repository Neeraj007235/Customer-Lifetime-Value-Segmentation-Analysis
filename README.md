# 🛒 Customer Lifetime Value & Segmentation Analysis

## 🚀 Project Overview
**Business Problem:** E-commerce businesses often struggle to identify high-value customers and reduce churn. This project analyzes transactional data from a UK-based online retailer to uncover customer purchasing behavior, segment users strategically, and estimate **Customer Lifetime Value (CLV)** to support data-driven marketing decisions.

This analysis moves beyond simple data processing into **Business Intelligence**, providing actionable insights for loyalty rewards, retargeting campaigns, and revenue optimization.

---

## 📊 Business KPI Dashboard
*Note: These KPIs are calculated from the cleaned dataset (Online Retail II).*

- **Total Revenue:** £15,027,333.55
- **Total Unique Customers:** 5,817
- **Average Order Value (AOV):** £416.87
- **Repeat Purchase Rate:** 72.29%
- **Top 20% Revenue Contribution:** 76.98% (Pareto Principle in action)
- **Avg Customer CLV:** £2,583.35

---

## 📈 Key Insights & Findings
- **High Concentration in UK:** ~83% of total revenue comes from the United Kingdom.  
- **Revenue Skewed to Top Customers:** "Best Customers" contribute **53.57% of revenue**, showing high dependency on a small group.  
- **Seasonality Observed:** Revenue peaks in **November** (pre-holiday) and declines slightly in December; slow periods occur around **March** and **July**, indicating seasonal trends.  
- **Skewed Monetary Distribution:** A small number of high-spending "Whale" customers dominate revenue (Monetary skewness = 26.02).  
- **Segment Insights:**  
  - **Best Customers:** 53.57% of revenue  
  - **Loyal Customers:** 22.34% of revenue  
  - **At Risk:** 14.60% of revenue  
  - **Lost Customers:** 4.83% of revenue  
  - **Others:** 4.66% of revenue  
---

## 🔹 Methodology & Project Phases

### Phase 1: Data Cleaning
- Handled missing **Customer IDs**.  
- Removed **Cancelled Orders** (Invoices starting with 'C').  
- Filtered invalid quantities and negative prices.  
- Created `TotalPrice` column and standardized datetime formats.

### Phase 2: Exploratory Data Analysis
- Plotted **monthly revenue trends**, top countries by revenue, and top-selling products.

### Phase 3: RFM & CLV Estimation
- **Recency (R):** Days since last purchase  
- **Frequency (F):** Number of unique invoices  
- **Monetary (M):** Total spend per customer  
- **Average Order Value (AOV):** `Monetary / Frequency`  
- **CLV Proxy:** Used **total historical spend (`Monetary`)** as CLV (no assumptions about lifespan).

### Phase 4: Customer Segmentation
- **Manual RFM Scoring:** Quantiles (1–4) created segments: *Best Customers, Loyal, At Risk, Lost, Others*  
- **K-Means Clustering:** Unsupervised clustering on scaled RFM values to discover natural customer groupings.

### Phase 5: Advanced Visualizations
- Histograms of R, F, M, and CLV distributions.  
- Segment distribution pie chart.  
- K-Means cluster scatterplots (Recency vs Frequency).

---

## 🧰 Tech Stack
- **Languages:** Python (3.10+)
- **Data Manipulation:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn (K-Means, StandardScaler)
- **Environment:** Jupyter Notebook, VS Code

---

## 📂 Project Structure
```
customer-segmentation-analysis/
│
├── data/
│   ├── raw/                # Original dataset (online_retail_II.csv)
│   └── processed/          # Cleaned and segmented data
│
├── notebooks/
│   └── 01_EDA_and_RFM.ipynb # Complete analysis with storytelling and plots
│
├── src/                    # Modular Python scripts
│   ├── data_cleaning.py
│   ├── rfm_analysis.py
│   ├── segmentation.py
│   └── visualization.py
│
├── reports/
│   └── figures/            # Saved plots (Revenue trends, Distributions, Clusters)
│
├── requirements.txt        # Project dependencies
├── main.py                 # Full pipeline execution script
└── README.md               # Business-centric documentation
```

---

## 🛠️ How to Run

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Full Pipeline:**
   ```bash
   python main.py
   ```

3. **Explore Notebook:**
   Open `notebooks/01_EDA_and_RFM.ipynb` for the deep-dive analysis.

---

## 🏁 Business Recommendations
- **Best Customers:** Implement exclusive loyalty rewards and early access to new products.
- **Loyal Customers:** Focus on cross-selling and up-selling via personalized recommendations.
- **At Risk:** Launch automated retargeting emails with "We Miss You" discounts.
- **Lost Customers:** Analyze churn reasons and determine if reactivation costs outweigh potential lifetime value.
