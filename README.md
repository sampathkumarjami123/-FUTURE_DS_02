# FUTURE_DS_02 — Customer Retention & Churn Analysis

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-green?logo=pandas)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Seaborn-orange)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![Internship](https://img.shields.io/badge/Future%20Interns-DS%20Track-blueviolet)

---

## 📌 Project Overview

This project was completed as **Task 2** of the Future Interns Data Science & Analytics internship track.

**Objective:** Analyze customer data for a subscription-based telecom business to uncover churn patterns, measure retention drivers, perform cohort analysis, and deliver actionable business recommendations.

---

## 📊 Key Results

| Metric | Value |
|--------|-------|
| Dataset Size | 2,000 customers · 18 features |
| Overall Churn Rate | **17.6%** |
| Basic Plan Churn | **27.7%** (highest risk segment) |
| Premium Plan Churn | **9.6%** (best retention) |
| Avg CLV — Retained | **$902** |
| Avg CLV — Churned | **$630** |
| Estimated Revenue at Risk | **$300,792** |
| Projected Revenue Recovery (recommendations) | **$40,000–$55,000** |

---

## 🗂️ Repository Structure

```
FUTURE_DS_02/
│
├── data/
│   └── telecom_churn_data.csv          # Synthetic telecom dataset (2,000 rows)
│
├── notebooks/
│   ├── FUTURE_DS_02_Churn_Analysis.ipynb           # Source notebook
│   └── FUTURE_DS_02_Churn_Analysis_Executed.ipynb  # Fully executed with outputs
│
├── reports/
│   ├── FUTURE_DS_02_Analysis_Report.md  # Full written analysis report
│   └── key_metrics.csv                  # KPI summary table
│   └── cohort_summary.csv               # Cohort-level statistics
│
├── visuals/
│   ├── 01_overview_dashboard.png        # KPI tiles + 4 key charts
│   ├── 02_eda_churn_drivers.png         # 6-panel EDA chart
│   ├── 03_correlation_heatmap.png       # Feature correlation matrix
│   ├── 04_cohort_analysis.png           # Quarterly cohort comparison
│   ├── 05_retention_matrix.png          # Tenure × Plan retention heatmap
│   ├── 06_clv_analysis.png              # CLV distribution + segments
│   ├── 07_risk_factors.png              # Services, products, payment method
│   └── 08_executive_summary.png        # Dark-theme executive dashboard
│
└── src/
    ├── generate_dataset.py              # Reproducible dataset generation
    └── run_analysis.py                  # Full pipeline (all visuals + reports)
```

---

## 🔍 Analysis Breakdown

### 1. Data Cleaning & Feature Engineering
- Validated all 2,000 records; no duplicates or unexpected nulls
- Engineered: `age_group`, `tenure_band`, `charge_bucket`, `clv_segment`, `cohort_quarter`

### 2. Exploratory Data Analysis (EDA)
- Distribution analysis across plan, region, gender, age
- Feature correlation analysis: no single feature strongly predicts churn in isolation (`monthly_charge` at −0.18 is the strongest individual correlation), confirming churn is driven by **combinations** of factors rather than one variable alone
- `payment_delays` and `support_calls` remain the most useful individual behavioural flags despite modest correlation

### 3. Churn Pattern Analysis
- Churn by plan, region, age group, tenure band, payment method, and satisfaction
- Churn stays elevated across the **entire first 12 months** (19–21%), peaking at the 7–12 month mark, before dropping past month 13
- Basic plan customers churn at nearly **3× the rate** of Premium customers

### 4. Cohort Retention Analysis
- 10 quarterly acquisition cohorts tracked from Q1 2022 to Q2 2024
- Early cohorts (2022) show 86%+ retention; 2023 Q3–Q4 dip below 80%
- CLV by cohort confirms the business relies on tenure accumulation for value creation

### 5. CLV Analysis
- CLV distribution comparison: Retained avg $902 vs Churned avg $630
- Retention heatmap (Tenure × Plan) shows Premium holding 83–96% retention across all tenure bands, while Basic retains only 64–74% regardless of tenure — plan type, not tenure, is the dominant driver for this segment
- VIP customers (CLV > $1,200) churn at only **7.9%** vs 23.5% for Low-CLV

### 6. Risk Factor Deep Dive
- Tech Support and Online Backup show **no meaningful churn reduction** in this dataset — a useful negative finding worth validating via pilot before investing in bundling
- Product count does not show a clean linear relationship with churn (2-product customers churn most, 1-product customers churn least)
- E-Wallet and Cash payers churn most (~19–20%); Bank Transfer customers churn least (15.9%)

---

## 💡 Top Recommendations

| Priority | Action | Est. Revenue Impact |
|----------|--------|---------------------|
| 🔴 High | Structured first-year (0–12 mo) onboarding & check-in program | ~$25,000 |
| 🔴 High | Basic→Standard upgrade campaign with limited-time discount | ~$14,000 |
| 🟠 Med | Proactive outreach trigger at 2nd support call | ~$15,000 |
| 🟠 Med | 3-stage payment delay recovery workflow | ~$15,000 |
| 🟢 Low | Add-on bundling — validate via pilot before scaling | Risk-avoidance value |
| 🟢 Low | Month-12 loyalty milestone reward | ~$10,000 |

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|------|---------|
| Python 3.10+ | Core analysis language |
| pandas | Data manipulation and aggregation |
| numpy | Numerical computations |
| matplotlib | Custom chart creation |
| seaborn | Statistical visualizations |
| Jupyter Notebook | Interactive analysis environment |

---

## ▶️ How to Run

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/FUTURE_DS_02.git
cd FUTURE_DS_02

# 2. Install dependencies
pip install pandas numpy matplotlib seaborn jupyter nbformat

# 3. Generate the dataset
python src/generate_dataset.py

# 4. Run full analysis pipeline (all charts + reports)
python src/run_analysis.py

# 5. Or open the Jupyter Notebook
jupyter notebook notebooks/FUTURE_DS_02_Churn_Analysis.ipynb
```

---

## 📁 Dataset Description

The dataset (`telecom_churn_data.csv`) is a **synthetic telecom subscription dataset** of 2,000 customers generated to mirror real-world churn dynamics, including:
- Realistic churn rates (~18%) with built-in correlations between features and churn
- Temporal data (join dates spanning Jan 2022 – Jun 2024)
- Feature interactions matching industry-known patterns (Basic plan = higher churn, longer tenure = lower churn)

The synthetic approach ensures complete data privacy while enabling full analytical richness.

---

## 📧 Contact

**Internship Program:** Future Interns  
**Website:** [futureinterns.com](https://futureinterns.com)  
**LinkedIn:** [linkedin.com/company/future-interns](https://www.linkedin.com/company/future-interns/)  
**Email:** contact@futureinterns.com

---

*Submitted as part of the Future Interns Data Science & Analytics Internship — Task 2 (FUTURE_DS_02)*
