"""
Synthetic Telecom Customer Churn Dataset Generator
Mimics real-world subscription business data for FUTURE_DS_02
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)
N = 2000

start_date = datetime(2022, 1, 1)
end_date   = datetime(2024, 6, 30)

def rand_date(start, end, n):
    delta = (end - start).days
    return [start + timedelta(days=int(d)) for d in np.random.randint(0, delta, n)]

customer_ids     = [f"CUST{str(i).zfill(5)}" for i in range(1, N+1)]
join_dates       = rand_date(start_date, end_date, N)
genders          = np.random.choice(["Male", "Female", "Other"], N, p=[0.48, 0.48, 0.04])
ages             = np.random.randint(18, 70, N)
regions          = np.random.choice(["North", "South", "East", "West", "Central"], N)
plans            = np.random.choice(["Basic", "Standard", "Premium"], N, p=[0.35, 0.40, 0.25])

plan_charges = {"Basic": 29.99, "Standard": 59.99, "Premium": 99.99}
monthly_charge = np.array([plan_charges[p] for p in plans])
monthly_charge += np.random.normal(0, 3, N)

tenure = np.array([(end_date - j).days // 30 for j in join_dates])
tenure = np.clip(tenure, 1, 30)

support_calls  = np.random.poisson(1.5, N)
payment_delays = np.random.poisson(0.8, N)

churn_prob = (
    0.08
    + (plans == "Basic")   * 0.12
    - (plans == "Premium") * 0.06
    + support_calls        * 0.04
    + payment_delays       * 0.05
    - (tenure > 12)        * 0.08
    + (ages < 25)          * 0.05
    + (ages > 60)          * 0.04
)
churn_prob = np.clip(churn_prob, 0.02, 0.90)
churned = (np.random.rand(N) < churn_prob).astype(int)

churn_dates = []
for i in range(N):
    if churned[i]:
        months_active = np.random.randint(1, max(tenure[i], 2))
        cd = join_dates[i] + timedelta(days=months_active*30)
        churn_dates.append(min(cd, end_date).strftime("%Y-%m-%d"))
    else:
        churn_dates.append(None)

num_products       = np.random.choice([1, 2, 3, 4], N, p=[0.3, 0.35, 0.25, 0.10])
has_tech_support   = np.random.choice([0, 1], N, p=[0.45, 0.55])
has_online_backup  = np.random.choice([0, 1], N, p=[0.40, 0.60])
payment_method     = np.random.choice(
    ["Credit Card", "Bank Transfer", "E-Wallet", "Cash"], N, p=[0.35, 0.30, 0.25, 0.10])
satisfaction_score = np.clip(np.random.normal(3.5, 1.0, N), 1, 5).round(1)

clv = monthly_charge * tenure * (1 - 0.02 * support_calls)
clv = np.round(np.clip(clv, 0, None), 2)

df = pd.DataFrame({
    "customer_id":        customer_ids,
    "join_date":          [d.strftime("%Y-%m-%d") for d in join_dates],
    "churn_date":         churn_dates,
    "churned":            churned,
    "gender":             genders,
    "age":                ages,
    "region":             regions,
    "plan":               plans,
    "monthly_charge":     monthly_charge.round(2),
    "tenure_months":      tenure,
    "support_calls":      support_calls,
    "payment_delays":     payment_delays,
    "num_products":       num_products,
    "has_tech_support":   has_tech_support,
    "has_online_backup":  has_online_backup,
    "payment_method":     payment_method,
    "satisfaction_score": satisfaction_score,
    "clv":                clv
})

df.to_csv("/home/claude/FUTURE_DS_02/data/telecom_churn_data.csv", index=False)
print(f"Dataset saved: {len(df)} rows")
print(f"Churn rate: {df['churned'].mean():.2%}")
print(df.head(3).to_string())
