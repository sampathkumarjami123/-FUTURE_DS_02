# Customer Retention & Churn Analysis Report
## FUTURE_DS_02 — Future Interns | Data Science & Analytics Track

---

**Analyst:** *(Your Name)*  
**Internship Track:** Data Science & Analytics  
**Repository:** `FUTURE_DS_02`  
**Analysis Period:** January 2022 – June 2024  
**Dataset:** Telecom Subscription Customers (2,000 records, 18 features)  
**Tools Used:** Python · pandas · matplotlib · seaborn · Jupyter Notebook  

---

## 1. Executive Summary

A subscription-based telecom company is experiencing a **17.6% customer churn rate**, translating to **352 customers lost** and an estimated **$300,792 in revenue at risk**. This report delivers a full analytical breakdown of churn drivers, retention patterns, cohort behaviour, and customer lifetime value — with prioritised, actionable recommendations to reduce churn by an estimated 10–14% within 2–3 quarters.

| Metric | Value |
|--------|-------|
| Total Customers | 2,000 |
| Churned Customers | 352 (17.6%) |
| Retained Customers | 1,648 (82.4%) |
| Average CLV (All) | $854.52 |
| Average CLV (Retained) | $902.43 |
| Average CLV (Churned) | $630.21 |
| Estimated Revenue at Risk | $300,792 |

---

## 2. Data Overview & Cleaning

### Dataset Description
The dataset covers 2,000 telecom subscribers with the following feature categories:

| Category | Features |
|----------|----------|
| Identity | `customer_id`, `join_date`, `churn_date` |
| Target | `churned` (binary: 0 = retained, 1 = churned) |
| Demographic | `gender`, `age`, `region` |
| Subscription | `plan`, `monthly_charge`, `tenure_months` |
| Behaviour | `support_calls`, `payment_delays`, `num_products` |
| Add-ons | `has_tech_support`, `has_online_backup` |
| Financial | `payment_method`, `clv` |
| Satisfaction | `satisfaction_score` (1–5 scale) |

### Data Quality
- **No duplicate records** found across 2,000 rows.
- **`churn_date` nulls (1,648):** Expected — only churned customers have a churn date. Not a data quality issue.
- All numeric fields are within expected ranges; no outlier removal required.
- **Engineered features** created: `age_group`, `tenure_band`, `charge_bucket`, `clv_segment`, `cohort_quarter`.

---

## 3. Exploratory Data Analysis

### 3.1 Customer Base Distribution
- **Plan mix:** Basic (34%), Standard (41%), Premium (25%)
- **Regions:** Roughly even distribution across North, South, East, West, and Central
- **Gender:** Near-equal split (Male 48%, Female 48%, Other 4%)
- **Tenure:** Ranges from 1 to 30 months; median ~15 months

### 3.2 Correlation Analysis
Correlations with `churned` (Pearson):

| Feature | Correlation |
|---------|-------------|
| `payment_delays` | +0.13 (strongest positive predictor) |
| `support_calls` | +0.13 |
| `has_tech_support` | +0.04 |
| `num_products` | +0.01 |
| `age` | +0.00 |
| `has_online_backup` | −0.00 |
| `satisfaction_score` | −0.03 |
| `tenure_months` | −0.06 |
| `clv` | −0.15 |
| `monthly_charge` | −0.18 (strongest negative predictor) |

> No single feature has a strong linear correlation with churn — the highest magnitude is `monthly_charge` at −0.18. This tells us churn in this dataset is driven by **combinations of factors** (e.g., Basic plan + payment delays + support calls together) rather than any one variable acting alone, which is why the segment-level breakdowns in Sections 4–7 are more informative than the correlation table alone. `payment_delays` and `support_calls` are still the most useful individual behavioural signals for proactive flagging, even though their correlation is modest.

---

## 4. Churn Pattern Analysis

### 4.1 Churn by Subscription Plan

| Plan | Customers | Churned | Churn Rate | Avg CLV |
|------|-----------|---------|------------|---------|
| Basic | 679 | 188 | **27.7%** | $437 |
| Standard | 820 | 116 | 14.1% | $848 |
| Premium | 501 | 48 | **9.6%** | $1,430 |

**Key finding:** Basic plan churn is nearly **3× higher** than Premium. This is the single largest addressable churn segment.

### 4.2 Churn by Tenure Band

| Tenure | Churn Rate |
|--------|------------|
| 0–3 months | 19.3% |
| 4–6 months | 20.1% |
| 7–12 months | 20.9% (highest) |
| 13–18 months | 16.2% |
| 19+ months | 15.5% (lowest) |

Churn is elevated and fairly flat across the first 12 months, then drops meaningfully past the 13-month mark. This indicates the **first year as a whole** — not just the first few months — is the critical retention window, with the steepest risk concentrated around the 7–12 month mark, likely a renewal/contract-review point.

### 4.3 Churn by Age Group

| Age Group | Churn Rate |
|-----------|------------|
| 18–25 | 19.7% (highest) |
| 26–35 | 15.7% |
| 36–45 | 18.2% |
| 46–55 | 15.8% |
| 56–70 | 18.7% |

Young adults (18–25) churn at the highest rate, with the 36–45 and 56–70 groups also somewhat elevated relative to the 26–35 and 46–55 groups. The effect is real but moderate (a ~4-point spread), suggesting age is a secondary rather than primary driver.

### 4.4 Churn by Region

| Region | Churn Rate |
|--------|------------|
| East | 19.6% (highest) |
| North | 18.5% |
| South | 18.1% |
| West | 17.6% |
| Central | 14.3% (lowest) |

All five regions fall within a 14–20% churn range, indicating churn is not primarily geography-driven. **Central** stands out with a notably lower churn rate, while **East** is the highest — worth a closer look at regional service quality or competitive pressure in the East.

---

## 5. Cohort Retention Analysis

Cohorts are defined by the customer's acquisition quarter (Q1 2022 through Q2 2024).

| Cohort | Customers | Churned | Retention Rate | Avg CLV |
|--------|-----------|---------|----------------|---------|
| 2022 Q1 | 212 | 29 | **86.3%** | $1,613 |
| 2022 Q2 | 215 | 30 | **86.0%** | $1,467 |
| 2022 Q3 | 199 | 30 | 84.9% | $1,307 |
| 2022 Q4 | 184 | 37 | 79.9% | $1,109 |
| 2023 Q1 | 185 | 30 | 83.8% | $940 |
| 2023 Q2 | 192 | 31 | 83.9% | $784 |
| 2023 Q3 | 182 | 37 | **79.7%** | $597 |
| 2023 Q4 | 208 | 46 | **77.9%** | $427 |
| 2024 Q1 | 216 | 45 | 79.2% | $228 |
| 2024 Q2 | 207 | 37 | 82.1% | $80 |

### Cohort Insights
1. **Early cohorts (2022 Q1–Q2)** have the highest retention (86%+) and highest CLV — these are the company's most valuable long-term customers.
2. **2023 Q3 and Q4 cohorts** show the worst retention rates (below 80%), suggesting an acquisition quality or onboarding issue emerged in H2 2023.
3. **CLV by cohort declines naturally** with more recent acquisition (less time to accumulate value), but the drop in 2023 Q4's retention is a genuine concern beyond tenure effects.
4. The business should set a **minimum 85% retention target per cohort** and monitor monthly.

---

## 6. Customer Lifetime Value (CLV) Analysis

### 6.1 CLV by Churn Status

| Segment | Min CLV | Avg CLV | Max CLV |
|---------|---------|---------|---------|
| Retained | $0 | $902.43 | $2,534 |
| Churned | $0 | $630.21 | $2,108 |
| All | $0 | $854.52 | $2,534 |

Retained customers generate **43% more CLV** on average than churned customers.

### 6.2 CLV Segments

| CLV Segment | Customers | Churn Rate |
|-------------|-----------|------------|
| Low (<$300) | 468 | 23.5% |
| Mid ($300–$700) | 557 | 21.7% |
| High ($700–$1,200) | 432 | 18.1% |
| VIP (>$1,200) | 543 | 7.9% |

Higher-CLV customers are significantly less likely to churn. **VIP customers churn at roughly one-third the rate of Low-CLV customers** — protecting this segment is critical.

### 6.3 Retention Rate Matrix (Tenure × Plan)

The combination of **Premium plan + 4–6 months tenure** achieves the strongest retention at roughly **94%**, with Premium holding 83–96% retention across all tenure bands. Conversely, **Basic plan customers retain at only 64–74%** regardless of tenure band — the plan itself, more than tenure, is the dominant driver of retention risk for this segment.

---

## 7. Risk Factor Analysis

### 7.1 Add-On Services
| Condition | Churn Rate |
|-----------|------------|
| No Tech Support | 15.9% |
| Has Tech Support | 19.0% |
| No Online Backup | 17.8% |
| Has Online Backup | 17.4% |

In this dataset, having Tech Support or Online Backup does **not** show a meaningful churn-reducing effect on its own — the differences are within noise (≤3.5 points) and Tech Support actually trends slightly higher. This is a useful finding in itself: it suggests add-on adoption alone isn't a retention lever here, and the business should validate this against real usage data rather than assuming bundling automatically helps. **Recommendation 5 below has been adjusted accordingly** — bundling should be tested via a controlled pilot rather than rolled out on the assumption of a guaranteed effect.

### 7.2 Number of Products

Churn does not decrease monotonically with product count in this dataset:
- 1 product: 15.4% churn (lowest)
- 2 products: 20.3% churn (highest)
- 3 products: 17.1% churn
- 4 products: 16.3% churn

There is no clean linear relationship here — 2-product customers churn most, while 1-product customers churn least. This is worth flagging rather than over-interpreting: **cross-sell count alone is not a reliable retention predictor** in this data, and the business should investigate which specific product combinations (not just count) correlate with retention.

### 7.3 Payment Method

| Method | Churn Rate |
|--------|------------|
| E-Wallet | 19.8% (highest) |
| Cash | 19.5% |
| Credit Card | 17.2% |
| Bank Transfer | 15.9% (lowest) |

Customers paying via **Bank Transfer** churn least, while **E-Wallet** and **Cash** payers churn most. Automated, less "actively managed" payment methods (bank transfer) appear to correlate with lower churn — possibly because switching requires more deliberate effort, or because these customers are demographically different.

---

## 8. Business Insights & Recommendations

### 🔴 Priority 1 — First-Year Retention Program (Months 0–12)

**Insight:** Churn is elevated and fairly flat across the entire first 12 months (19–21%), with the highest point at months 7–12 — not just the initial sign-up period.  
**Recommendation:** Implement a **structured first-year retention program**:
- Personalised welcome call within 48 hours of sign-up
- Proactive check-in email at Month 1, 3, 6, and especially **Month 9** (ahead of the 7–12 month risk peak)
- Assign a customer success rep to accounts flagged with low satisfaction or high support calls
- **Estimated impact:** 10–15% reduction in first-year churn → ~$25,000 revenue retained

---

### 🔴 Priority 2 — Basic Plan Upgrade Campaign

**Insight:** Basic plan customers churn at 27.7% with avg CLV of only $437 — nearly 3× higher churn and 3× lower CLV than Premium.  
**Recommendation:** Run a **targeted upgrade campaign**:
- Offer Basic→Standard migration at 40–50% discount for the first 2 months
- Highlight feature benefits (not just price) in the offer
- Target customers who are 3–9 months into their tenure (past initial friction, not yet churned)
- **Estimated impact:** 5% conversion of Basic base (~34 upgrades × ~$411 avg CLV gain each) adds ~$14,000 in CLV

---

### 🟠 Priority 3 — Proactive Support Escalation

**Insight:** Customers with 3+ support calls churn at **25.3%** — notably higher than the 17.6% baseline.  
**Recommendation:** Build a **support-triggered retention workflow**:
- After a customer's 2nd support call within 60 days, auto-flag them for outbound retention outreach
- Retention team contacts with a "service check-in" framing (not a sales call)
- Offer a courtesy credit or upgrade trial to high-value flagged customers
- **Estimated impact:** 15–20% churn reduction in this segment → ~$15,000 revenue protected

---

### 🟠 Priority 4 — Payment Delay Recovery Workflow

**Insight:** Each payment delay adds measurably to churn probability; customers with 2+ delays churn at **24.0%** vs the 17.6% baseline.  
**Recommendation:** Implement a **3-stage payment recovery workflow**:
1. Day 1: Friendly SMS reminder
2. Day 3: Email with one-click payment link + payment plan option
3. Day 7: Human outreach call for accounts with delay history
- **Estimated impact:** 15–20% churn reduction in high-delay segment → ~$15,000 revenue retained

---

### 🟢 Priority 5 — Validate Add-On Bundling Before Scaling

**Insight:** Unlike many telecom benchmarks, this dataset shows **no clear churn reduction** from Tech Support or Online Backup adoption (churn rates within ~3 points of each other, and not consistently in the expected direction). Similarly, churn does not fall cleanly as product count increases.  
**Recommendation:** Before investing in a bundling campaign, run a **small controlled pilot**:
- Offer free 3-month Tech Support + Online Backup trials to a random sample of new customers
- Compare 6-month retention against a control group that doesn't receive the trial
- Only scale the bundling strategy if the pilot shows a statistically meaningful retention lift
- **Why this matters:** Acting on an assumed effect that isn't present in the data risks misallocating budget; a pilot avoids that while keeping the option open
- **Estimated cost:** Low (pilot scope only) — value comes from avoiding a larger wasted investment

---

### 🟢 Priority 6 — Month-12 Loyalty Milestone

**Insight:** Churn drops sharply after the 12-month mark. This is the key loyalty threshold.  
**Recommendation:** Create a **"1-Year Member" milestone reward**:
- Surprise and delight: one free month, exclusive feature unlock, or plan upgrade
- Anniversary email at Month 11 to build anticipation
- This anchors customers through the high-risk early period with a forward-looking incentive
- **Estimated impact:** 10–15% improvement in Month-9-to-12 retention window

---

## 9. Summary of Business Impact

| Recommendation | Target Segment | Est. Churn Reduction | Est. Revenue Retained |
|----------------|---------------|---------------------|----------------------|
| Early-year onboarding & check-ins | 0–12 mo customers | 10–15% | ~$25,000 |
| Basic→Standard upgrade | Basic plan holders | 5% conversion | ~$14,000 |
| Support escalation workflow | 2+ support calls | 15–20% | ~$15,000 |
| Payment delay recovery | 1+ payment delays | 15–20% | ~$15,000 |
| Add-on bundling pilot | Test segment only | TBD (pilot) | Risk-avoidance value |
| Month-12 loyalty milestone | 9–12 mo customers | 8–12% | ~$10,000 |
| **Combined (realistic overlap-adjusted)** | | **~10–14% total reduction** | **~$40,000–$55,000** |

---

## 10. Conclusion

This analysis confirms that customer churn is not random — it is **predictable and preventable**. The strongest churn signals are payment delays, high support call volume, and Basic plan subscription; tenure also matters, but risk stays elevated across the entire first year rather than concentrating only in the first few months. Targeting interventions around these signals offers the clearest path to measurable retention improvement.

A rigorous implementation of the recommendations above, combined with ongoing cohort monitoring, is estimated to reduce overall churn from 17.6% toward **15.5–16%** within 2–3 quarters, recovering an estimated **$40,000–$55,000** in annual revenue. The add-on bundling idea should be validated through a small pilot before scaling, since this dataset did not show a clear retention benefit from existing add-on adoption.

---

*This report was prepared as part of the Future Interns Data Science & Analytics Internship Program — Task 2 (FUTURE_DS_02).*  
*All analysis was performed using Python (pandas, matplotlib, seaborn) on a synthetic dataset designed to mirror real-world telecom subscription data.*
