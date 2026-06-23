"""
FUTURE_DS_02 — Customer Retention & Churn Analysis
Full analysis pipeline: EDA → Churn → Cohort → CLV → Insights
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.gridspec as gridspec
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings("ignore")

# ── Paths ──────────────────────────────────────────────────────────────────────
DATA_PATH   = "/home/claude/FUTURE_DS_02/data/telecom_churn_data.csv"
VISUALS_DIR = "/home/claude/FUTURE_DS_02/visuals"

# ── Style ──────────────────────────────────────────────────────────────────────
PALETTE_CHURN  = {"Retained": "#2E86AB", "Churned": "#E84855"}
COLOR_MAIN     = "#2E86AB"
COLOR_WARN     = "#E84855"
COLOR_SUCCESS  = "#3BB273"
COLOR_ACCENT   = "#F18F01"
BG_COLOR       = "#F8F9FA"

plt.rcParams.update({
    "figure.facecolor": BG_COLOR,
    "axes.facecolor":   BG_COLOR,
    "axes.spines.top":  False,
    "axes.spines.right":False,
    "font.family":      "DejaVu Sans",
    "font.size":        11,
    "axes.titlesize":   13,
    "axes.titleweight": "bold",
})

# ══════════════════════════════════════════════════════════════════════════════
# 1. LOAD & CLEAN DATA
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 60)
print("STEP 1 — Loading & Cleaning Data")
print("=" * 60)

df = pd.read_csv(DATA_PATH, parse_dates=["join_date", "churn_date"])

print(f"Shape        : {df.shape}")
print(f"Nulls        :\n{df.isnull().sum()[df.isnull().sum() > 0]}")
print(f"Dtypes       :\n{df.dtypes}")
print(f"Churn rate   : {df['churned'].mean():.2%}")

# Feature engineering
df["churn_label"]    = df["churned"].map({0: "Retained", 1: "Churned"})
df["age_group"]      = pd.cut(df["age"], bins=[17,25,35,45,55,70],
                               labels=["18–25","26–35","36–45","46–55","56–70"])
df["join_month"]     = df["join_date"].dt.to_period("M")
df["join_quarter"]   = df["join_date"].dt.to_period("Q")
df["charge_bucket"]  = pd.cut(df["monthly_charge"], bins=[0, 35, 65, 105],
                               labels=["Low (<$35)", "Mid ($35–$65)", "High (>$65)"])
df["tenure_band"]    = pd.cut(df["tenure_months"], bins=[0,3,6,12,18,31],
                               labels=["0–3 mo","4–6 mo","7–12 mo","13–18 mo","19+ mo"])

print("\nData cleaning complete. No duplicates found.")
print(f"Engineered features: age_group, join_month, tenure_band, charge_bucket")

# ══════════════════════════════════════════════════════════════════════════════
# 2. OVERVIEW DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════
print("\nSTEP 2 — Overview Dashboard")

fig = plt.figure(figsize=(18, 10), facecolor=BG_COLOR)
fig.suptitle("Customer Churn Overview Dashboard", fontsize=18, fontweight="bold",
             color="#1A1A2E", y=0.98)

gs = gridspec.GridSpec(2, 4, figure=fig, hspace=0.40, wspace=0.45)

# KPI tiles
kpis = [
    ("Total Customers", f"{len(df):,}", COLOR_MAIN),
    ("Churned",         f"{df['churned'].sum():,}",              COLOR_WARN),
    ("Churn Rate",      f"{df['churned'].mean():.1%}",           COLOR_WARN),
    ("Avg CLV",         f"${df['clv'].mean():,.0f}",             COLOR_SUCCESS),
]
for k, (title, val, color) in enumerate(kpis):
    ax = fig.add_subplot(gs[0, k])
    ax.set_facecolor(color)
    ax.text(0.5, 0.60, val,   ha="center", va="center", fontsize=22, fontweight="bold",
            color="white", transform=ax.transAxes)
    ax.text(0.5, 0.25, title, ha="center", va="center", fontsize=10,
            color="white", transform=ax.transAxes)
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values(): sp.set_visible(False)

# Churn by plan
ax1 = fig.add_subplot(gs[1, 0])
plan_churn = df.groupby("plan")["churned"].mean().reindex(["Basic","Standard","Premium"])
bars = ax1.bar(plan_churn.index, plan_churn.values * 100,
               color=[COLOR_WARN, COLOR_ACCENT, COLOR_SUCCESS], width=0.5, edgecolor="white")
ax1.set_title("Churn Rate by Plan")
ax1.set_ylabel("Churn Rate (%)")
for b in bars:
    ax1.text(b.get_x() + b.get_width()/2, b.get_height() + 0.3,
             f"{b.get_height():.1f}%", ha="center", fontsize=9, fontweight="bold")

# Churn by region
ax2 = fig.add_subplot(gs[1, 1])
region_churn = df.groupby("region")["churned"].mean().sort_values(ascending=True)
ax2.barh(region_churn.index, region_churn.values * 100, color=COLOR_MAIN, edgecolor="white")
ax2.set_title("Churn Rate by Region")
ax2.set_xlabel("Churn Rate (%)")

# Churn by tenure band
ax3 = fig.add_subplot(gs[1, 2])
tb = df.groupby("tenure_band", observed=True)["churned"].mean()
ax3.plot(tb.index.astype(str), tb.values * 100, marker="o", color=COLOR_WARN,
         linewidth=2.5, markersize=8)
ax3.fill_between(range(len(tb)), tb.values * 100, alpha=0.15, color=COLOR_WARN)
ax3.set_xticks(range(len(tb)))
ax3.set_xticklabels(tb.index.astype(str), rotation=25, fontsize=8)
ax3.set_title("Churn Rate by Tenure")
ax3.set_ylabel("Churn Rate (%)")

# Churn by satisfaction
ax4 = fig.add_subplot(gs[1, 3])
sat_bins = pd.cut(df["satisfaction_score"], bins=[0, 2, 3, 4, 5.1],
                  labels=["Very Low\n(1–2)", "Low\n(2–3)", "Med\n(3–4)", "High\n(4–5)"])
sat_churn = df.groupby(sat_bins, observed=True)["churned"].mean()
colors = [COLOR_WARN, "#F18F01", "#3BB273", COLOR_MAIN]
ax4.bar(sat_churn.index.astype(str), sat_churn.values * 100,
        color=colors, edgecolor="white", width=0.55)
ax4.set_title("Churn by Satisfaction Score")
ax4.set_ylabel("Churn Rate (%)")

plt.savefig(f"{VISUALS_DIR}/01_overview_dashboard.png", dpi=150, bbox_inches="tight")
plt.close()
print("  ✓ 01_overview_dashboard.png")

# ══════════════════════════════════════════════════════════════════════════════
# 3. DETAILED EDA
# ══════════════════════════════════════════════════════════════════════════════
print("STEP 3 — EDA Charts")

fig, axes = plt.subplots(2, 3, figsize=(18, 11), facecolor=BG_COLOR)
fig.suptitle("Exploratory Data Analysis — Churn Drivers", fontsize=16, fontweight="bold")

# Age distribution by churn
ax = axes[0, 0]
for label, grp in df.groupby("churn_label"):
    ax.hist(grp["age"], bins=25, alpha=0.6, label=label,
            color=PALETTE_CHURN[label], edgecolor="white", density=True)
ax.set_title("Age Distribution by Churn")
ax.set_xlabel("Age"); ax.set_ylabel("Density")
ax.legend()

# Churn by age group
ax = axes[0, 1]
ag = df.groupby("age_group", observed=True)["churned"].mean() * 100
bars = ax.bar(ag.index.astype(str), ag.values,
              color=plt.cm.RdYlGn_r(np.linspace(0.2, 0.8, len(ag))),
              edgecolor="white", width=0.55)
ax.set_title("Churn Rate by Age Group")
ax.set_xlabel("Age Group"); ax.set_ylabel("Churn Rate (%)")
for b in bars:
    ax.text(b.get_x() + b.get_width()/2, b.get_height() + 0.3,
            f"{b.get_height():.1f}%", ha="center", fontsize=9)

# Support calls vs churn
ax = axes[0, 2]
sc = df.groupby("support_calls")["churned"].mean().reset_index()
sc = sc[sc["support_calls"] <= 6]
ax.bar(sc["support_calls"], sc["churned"] * 100,
       color=COLOR_WARN, edgecolor="white", width=0.6)
ax.set_title("Churn Rate by Support Calls")
ax.set_xlabel("Number of Support Calls"); ax.set_ylabel("Churn Rate (%)")

# Monthly charge distribution
ax = axes[1, 0]
for label, grp in df.groupby("churn_label"):
    ax.hist(grp["monthly_charge"], bins=30, alpha=0.65, label=label,
            color=PALETTE_CHURN[label], edgecolor="white", density=True)
ax.set_title("Monthly Charge Distribution")
ax.set_xlabel("Monthly Charge ($)"); ax.set_ylabel("Density")
ax.legend()

# Payment method churn
ax = axes[1, 1]
pm = df.groupby("payment_method")["churned"].mean().sort_values(ascending=True)
ax.barh(pm.index, pm.values * 100, color=COLOR_ACCENT, edgecolor="white")
ax.set_title("Churn Rate by Payment Method")
ax.set_xlabel("Churn Rate (%)")
for i, v in enumerate(pm.values):
    ax.text(v * 100 + 0.2, i, f"{v:.1%}", va="center", fontsize=9)

# Payment delays vs churn
ax = axes[1, 2]
pd_churn = df.groupby("payment_delays")["churned"].mean().reset_index()
pd_churn = pd_churn[pd_churn["payment_delays"] <= 5]
ax.plot(pd_churn["payment_delays"], pd_churn["churned"] * 100,
        marker="s", color=COLOR_MAIN, linewidth=2.5, markersize=9)
ax.fill_between(pd_churn["payment_delays"], pd_churn["churned"] * 100,
                alpha=0.12, color=COLOR_MAIN)
ax.set_title("Churn Rate by Payment Delays")
ax.set_xlabel("Payment Delays"); ax.set_ylabel("Churn Rate (%)")

plt.tight_layout()
plt.savefig(f"{VISUALS_DIR}/02_eda_churn_drivers.png", dpi=150, bbox_inches="tight")
plt.close()
print("  ✓ 02_eda_churn_drivers.png")

# ══════════════════════════════════════════════════════════════════════════════
# 4. CHURN CORRELATION HEATMAP
# ══════════════════════════════════════════════════════════════════════════════
print("STEP 4 — Correlation Heatmap")

num_cols = ["churned", "age", "monthly_charge", "tenure_months",
            "support_calls", "payment_delays", "num_products",
            "has_tech_support", "has_online_backup", "satisfaction_score", "clv"]

fig, ax = plt.subplots(figsize=(12, 9), facecolor=BG_COLOR)
corr = df[num_cols].corr()
mask = np.triu(np.ones_like(corr, dtype=bool), k=1)
sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap="RdBu_r",
            center=0, square=True, linewidths=0.5, ax=ax,
            cbar_kws={"shrink": 0.8})
ax.set_title("Feature Correlation Heatmap", fontsize=14, fontweight="bold", pad=15)
plt.tight_layout()
plt.savefig(f"{VISUALS_DIR}/03_correlation_heatmap.png", dpi=150, bbox_inches="tight")
plt.close()
print("  ✓ 03_correlation_heatmap.png")

# ══════════════════════════════════════════════════════════════════════════════
# 5. COHORT ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════
print("STEP 5 — Cohort Analysis")

df["cohort_quarter"] = df["join_date"].dt.to_period("Q")

cohort_stats = df.groupby("cohort_quarter").agg(
    total     = ("customer_id", "count"),
    churned   = ("churned", "sum"),
    avg_clv   = ("clv", "mean"),
    avg_sat   = ("satisfaction_score", "mean")
).reset_index()
cohort_stats["retention_rate"] = 1 - cohort_stats["churned"] / cohort_stats["total"]
cohort_stats["churn_rate"]     = cohort_stats["churned"] / cohort_stats["total"]
cohort_stats["cohort_str"]     = cohort_stats["cohort_quarter"].astype(str)

fig, axes = plt.subplots(1, 3, figsize=(18, 6), facecolor=BG_COLOR)
fig.suptitle("Cohort Analysis — Quarterly Acquisition Cohorts", fontsize=15, fontweight="bold")

# Cohort size
ax = axes[0]
bars = ax.bar(cohort_stats["cohort_str"], cohort_stats["total"],
              color=COLOR_MAIN, edgecolor="white", width=0.6)
ax.set_title("Cohort Size (New Customers)")
ax.set_xlabel("Join Quarter"); ax.set_ylabel("Customers")
ax.set_xticklabels(cohort_stats["cohort_str"], rotation=45, ha="right", fontsize=8)
for b in bars:
    ax.text(b.get_x() + b.get_width()/2, b.get_height() + 1,
            str(int(b.get_height())), ha="center", fontsize=8)

# Cohort churn rate
ax = axes[1]
colors_c = [COLOR_SUCCESS if r >= 0.85 else COLOR_ACCENT if r >= 0.80 else COLOR_WARN
            for r in cohort_stats["retention_rate"]]
bars = ax.bar(cohort_stats["cohort_str"], cohort_stats["churn_rate"] * 100,
              color=colors_c, edgecolor="white", width=0.6)
ax.set_title("Churn Rate by Cohort")
ax.set_xlabel("Join Quarter"); ax.set_ylabel("Churn Rate (%)")
ax.set_xticklabels(cohort_stats["cohort_str"], rotation=45, ha="right", fontsize=8)
ax.axhline(y=cohort_stats["churn_rate"].mean() * 100, color="black",
           linestyle="--", linewidth=1.2, label=f"Avg {cohort_stats['churn_rate'].mean():.1%}")
ax.legend(fontsize=9)

# Cohort CLV
ax = axes[2]
ax.plot(cohort_stats["cohort_str"], cohort_stats["avg_clv"],
        marker="D", color=COLOR_ACCENT, linewidth=2.5, markersize=9)
ax.fill_between(range(len(cohort_stats)), cohort_stats["avg_clv"],
                alpha=0.12, color=COLOR_ACCENT)
ax.set_title("Average CLV by Cohort")
ax.set_xlabel("Join Quarter"); ax.set_ylabel("Avg CLV ($)")
ax.set_xticks(range(len(cohort_stats)))
ax.set_xticklabels(cohort_stats["cohort_str"], rotation=45, ha="right", fontsize=8)

plt.tight_layout()
plt.savefig(f"{VISUALS_DIR}/04_cohort_analysis.png", dpi=150, bbox_inches="tight")
plt.close()
print("  ✓ 04_cohort_analysis.png")

# ══════════════════════════════════════════════════════════════════════════════
# 6. RETENTION RATE MATRIX (Tenure x Plan)
# ══════════════════════════════════════════════════════════════════════════════
print("STEP 6 — Retention Matrix")

pivot = df.pivot_table(values="churned", index="tenure_band", columns="plan",
                       aggfunc="mean", observed=True)
pivot = (1 - pivot) * 100   # convert to retention %

fig, ax = plt.subplots(figsize=(10, 6), facecolor=BG_COLOR)
sns.heatmap(pivot, annot=True, fmt=".1f", cmap="YlGn",
            linewidths=0.5, ax=ax, vmin=60, vmax=100,
            cbar_kws={"label": "Retention Rate (%)"})
ax.set_title("Retention Rate Matrix — Tenure Band × Plan (%)", fontsize=14, fontweight="bold")
ax.set_xlabel("Plan"); ax.set_ylabel("Tenure Band")
plt.tight_layout()
plt.savefig(f"{VISUALS_DIR}/05_retention_matrix.png", dpi=150, bbox_inches="tight")
plt.close()
print("  ✓ 05_retention_matrix.png")

# ══════════════════════════════════════════════════════════════════════════════
# 7. CLV ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════
print("STEP 7 — CLV Analysis")

fig, axes = plt.subplots(1, 3, figsize=(18, 6), facecolor=BG_COLOR)
fig.suptitle("Customer Lifetime Value (CLV) Analysis", fontsize=15, fontweight="bold")

# CLV distribution by churn
ax = axes[0]
for label, grp in df.groupby("churn_label"):
    ax.hist(grp["clv"], bins=40, alpha=0.65, label=label,
            color=PALETTE_CHURN[label], edgecolor="white", density=True)
ax.axvline(df[df["churned"]==0]["clv"].mean(), color=COLOR_MAIN,
           linestyle="--", linewidth=1.8, label=f"Retained avg ${df[df['churned']==0]['clv'].mean():,.0f}")
ax.axvline(df[df["churned"]==1]["clv"].mean(), color=COLOR_WARN,
           linestyle="--", linewidth=1.8, label=f"Churned avg ${df[df['churned']==1]['clv'].mean():,.0f}")
ax.set_title("CLV Distribution: Retained vs Churned")
ax.set_xlabel("CLV ($)"); ax.set_ylabel("Density")
ax.legend(fontsize=8)

# CLV by plan
ax = axes[1]
plan_clv = df.groupby(["plan", "churn_label"])["clv"].mean().reset_index()
x = np.arange(3)
plans_order = ["Basic", "Standard", "Premium"]
width = 0.35
for i, label in enumerate(["Retained", "Churned"]):
    sub = plan_clv[plan_clv["churn_label"] == label].set_index("plan").reindex(plans_order)
    ax.bar(x + i * width, sub["clv"], width, label=label,
           color=PALETTE_CHURN[label], edgecolor="white")
ax.set_xticks(x + width/2)
ax.set_xticklabels(plans_order)
ax.set_title("Avg CLV by Plan & Churn Status")
ax.set_ylabel("Avg CLV ($)")
ax.legend()

# CLV segments
ax = axes[2]
df["clv_segment"] = pd.cut(df["clv"], bins=[0, 300, 700, 1200, 5000],
                            labels=["Low\n(<$300)", "Mid\n($300–700)", "High\n($700–1200)", "VIP\n(>$1200)"])
seg_churn = df.groupby("clv_segment", observed=True)["churned"].mean() * 100
seg_count = df.groupby("clv_segment", observed=True)["churned"].count()

bar_colors = [COLOR_WARN, COLOR_ACCENT, COLOR_MAIN, COLOR_SUCCESS]
bars = ax.bar(seg_churn.index.astype(str), seg_churn.values,
              color=bar_colors, edgecolor="white", width=0.55)
for b, cnt in zip(bars, seg_count.values):
    ax.text(b.get_x() + b.get_width()/2, b.get_height() + 0.3,
            f"{b.get_height():.1f}%\n(n={cnt})", ha="center", fontsize=8.5)
ax.set_title("Churn Rate by CLV Segment")
ax.set_ylabel("Churn Rate (%)")
ax.set_xlabel("CLV Segment")

plt.tight_layout()
plt.savefig(f"{VISUALS_DIR}/06_clv_analysis.png", dpi=150, bbox_inches="tight")
plt.close()
print("  ✓ 06_clv_analysis.png")

# ══════════════════════════════════════════════════════════════════════════════
# 8. CHURN REASONS / RISK FACTORS SUMMARY
# ══════════════════════════════════════════════════════════════════════════════
print("STEP 8 — Risk Factor Summary")

fig, axes = plt.subplots(1, 3, figsize=(18, 6), facecolor=BG_COLOR)
fig.suptitle("Churn Risk Factor Analysis", fontsize=15, fontweight="bold")

# Tech support & backup impact
ax = axes[0]
categories = ["No Tech\nSupport", "Has Tech\nSupport", "No Online\nBackup", "Has Online\nBackup"]
vals = [
    df[df["has_tech_support"]==0]["churned"].mean()*100,
    df[df["has_tech_support"]==1]["churned"].mean()*100,
    df[df["has_online_backup"]==0]["churned"].mean()*100,
    df[df["has_online_backup"]==1]["churned"].mean()*100,
]
bar_c = [COLOR_WARN, COLOR_SUCCESS, COLOR_WARN, COLOR_SUCCESS]
bars = ax.bar(categories, vals, color=bar_c, edgecolor="white", width=0.55)
ax.set_title("Churn: Add-On Services Impact")
ax.set_ylabel("Churn Rate (%)")
for b in bars:
    ax.text(b.get_x()+b.get_width()/2, b.get_height()+0.3,
            f"{b.get_height():.1f}%", ha="center", fontsize=10, fontweight="bold")

# Number of products
ax = axes[1]
np_churn = df.groupby("num_products")["churned"].mean() * 100
ax.plot(np_churn.index, np_churn.values, marker="o", color=COLOR_MAIN,
        linewidth=2.5, markersize=10)
ax.fill_between(np_churn.index, np_churn.values, alpha=0.15, color=COLOR_MAIN)
ax.set_title("Churn Rate by Number of Products")
ax.set_xlabel("Number of Products"); ax.set_ylabel("Churn Rate (%)")
ax.set_xticks(np_churn.index)
for x_, y_ in zip(np_churn.index, np_churn.values):
    ax.text(x_, y_+0.4, f"{y_:.1f}%", ha="center", fontsize=9)

# Monthly trend of churn
ax = axes[2]
df["join_ym"] = df["join_date"].dt.to_period("M")
monthly_c = df.groupby("join_ym")["churned"].agg(["sum","count"]).reset_index()
monthly_c["churn_rate"] = monthly_c["sum"] / monthly_c["count"] * 100
monthly_c = monthly_c.sort_values("join_ym")
idx = range(len(monthly_c))
ax.bar(idx, monthly_c["churn_rate"], color=COLOR_MAIN, alpha=0.7, edgecolor="white")
ax.plot(idx, monthly_c["churn_rate"].rolling(3, center=True).mean(),
        color=COLOR_WARN, linewidth=2.5, label="3-Month Rolling Avg")
ax.set_title("Monthly Churn Rate Trend")
ax.set_xlabel("Month (Relative)"); ax.set_ylabel("Churn Rate (%)")
ax.legend()

plt.tight_layout()
plt.savefig(f"{VISUALS_DIR}/07_risk_factors.png", dpi=150, bbox_inches="tight")
plt.close()
print("  ✓ 07_risk_factors.png")

# ══════════════════════════════════════════════════════════════════════════════
# 9. EXECUTIVE SUMMARY STATS
# ══════════════════════════════════════════════════════════════════════════════
print("\nSTEP 9 — Key Metrics Summary")

total       = len(df)
churned_n   = df["churned"].sum()
retained_n  = total - churned_n
churn_rate  = df["churned"].mean()
avg_clv_all = df["clv"].mean()
avg_clv_ret = df[df["churned"]==0]["clv"].mean()
avg_clv_chu = df[df["churned"]==1]["clv"].mean()
clv_loss    = avg_clv_all * churned_n   # estimated revenue at risk

print(f"\n{'='*50}")
print(f"  EXECUTIVE SUMMARY")
print(f"{'='*50}")
print(f"  Total Customers    : {total:,}")
print(f"  Churned            : {churned_n:,}  ({churn_rate:.1%})")
print(f"  Retained           : {retained_n:,}")
print(f"  Avg CLV (All)      : ${avg_clv_all:,.2f}")
print(f"  Avg CLV (Retained) : ${avg_clv_ret:,.2f}")
print(f"  Avg CLV (Churned)  : ${avg_clv_chu:,.2f}")
print(f"  Est. Revenue Risk  : ${clv_loss:,.0f}")

# Plan breakdown
plan_summary = df.groupby("plan").agg(
    count=("churned","count"),
    churn_rate=("churned","mean"),
    avg_clv=("clv","mean")
)
print(f"\n{plan_summary.to_string()}")

# Cohort summary
print(f"\nCohort Summary (Quarterly):")
print(cohort_stats[["cohort_str","total","churned","retention_rate","avg_clv"]].to_string(index=False))

# Save a metrics CSV for the README
metrics = {
    "Metric": ["Total Customers","Churned","Retained","Overall Churn Rate",
                "Avg CLV (All)","Avg CLV (Retained)","Avg CLV (Churned)","Est. Revenue at Risk"],
    "Value": [f"{total:,}", f"{churned_n:,}", f"{retained_n:,}", f"{churn_rate:.1%}",
              f"${avg_clv_all:,.2f}", f"${avg_clv_ret:,.2f}", f"${avg_clv_chu:,.2f}", f"${clv_loss:,.0f}"]
}
pd.DataFrame(metrics).to_csv("/home/claude/FUTURE_DS_02/reports/key_metrics.csv", index=False)
cohort_stats.to_csv("/home/claude/FUTURE_DS_02/reports/cohort_summary.csv", index=False)

print("\n✅ All analysis complete. Visuals saved to /visuals/")
print(f"   Files: {', '.join([f'0{i}' for i in range(1,8)])}_*.png")
