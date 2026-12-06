import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Sahulat Payments Dashboard", layout="wide")

# Vibrant colour palette
COLORS = ["#FF2E93", "#00E5FF", "#FFD60A", "#7CFF4F", "#B388FF", "#FF7A00"]
BG = "#0B0B1E"
PANEL = "#17173A"
TEXT = "#F5F5FF"


def style_chart(fig, ax):
    """Give a matplotlib chart the dark look."""
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(PANEL)
    ax.tick_params(colors=TEXT)
    ax.xaxis.label.set_color(TEXT)
    ax.yaxis.label.set_color(TEXT)
    for spine in ax.spines.values():
        spine.set_color("#3A3A6A")
    ax.grid(axis="y", color="#3A3A6A", alpha=0.5)
    ax.set_axisbelow(True)


def finding(icon, title, text, color):
    """Draw one coloured key-finding card."""
    st.markdown(
        f"""
        <div style="background:{PANEL}; border-left:6px solid {color};
                    padding:14px 18px; border-radius:10px; margin-bottom:12px;">
            <div style="color:{color}; font-weight:700; font-size:15px;">{icon} {title}</div>
            <div style="color:{TEXT}; font-size:16px; margin-top:4px;">{text}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


st.title("💳 Sahulat Payments Dashboard")
st.caption("Cleaned payments data: 5,088 payments, Jan 2025 to Dec 2026")

# ---- Load the cleaned file safely ----
@st.cache_data
def load_clean():
    return pd.read_csv("output/payments_clean.csv", parse_dates=["paid_at"])


try:
    df = load_clean()
except FileNotFoundError:
    st.error("output/payments_clean.csv not found. Run clean_data.py first.")
    st.stop()

# ---- Sidebar filters ----
st.sidebar.header("Filters")
all_methods = sorted(df["method"].unique())
methods = st.sidebar.multiselect("Payment method", all_methods, default=all_methods)
include_outliers = st.sidebar.checkbox("Include outliers", value=True)

view = df[df["method"].isin(methods)]
if not include_outliers:
    view = view[~view["is_outlier"]]

if view.empty:
    st.warning("No data for these filters.")
    st.stop()

# ---- Numbers used by the metrics and the findings ----
total = view["amount_pkr"].sum()
median = view["amount_pkr"].median()
by_method = view.groupby("method")["amount_pkr"].sum().sort_values(ascending=False)
by_month = view.groupby(view["paid_at"].dt.strftime("%Y-%m"))["amount_pkr"].sum()
n_outliers = int(view["is_outlier"].sum())
n_fraud = int(view["is_flagged_fraud"].sum())
biggest = view["amount_pkr"].max()

# ---- Key numbers ----
c1, c2, c3, c4 = st.columns(4)
c1.metric("Payments", f"{len(view):,}")
c2.metric("Total (PKR)", f"{total:,.0f}")
c3.metric("Median (PKR)", f"{median:,.0f}")
c4.metric("Flagged as fraud", f"{n_fraud:,}")

# ---- Extra numbers for more findings ----
avg_by_method = view.groupby("method")["amount_pkr"].mean().sort_values(ascending=False)

fraud_rate = view.groupby("method")["is_flagged_fraud"].mean() * 100
fraud_rate = fraud_rate.sort_values(ascending=False)

weekday_counts = view["paid_at"].dt.day_name().value_counts()
hour_counts = view["paid_at"].dt.hour.value_counts()

outlier_money = view.loc[view["is_outlier"], "amount_pkr"].sum()
outlier_share = outlier_money / total * 100

by_year = view.groupby(view["paid_at"].dt.year)["amount_pkr"].sum()

# ---- Key findings ----
st.subheader("🔑 Key Findings")

findings = [
    ("🏆", "Top payment method",
     f"{by_method.index[0]} brings in the most money, "
     f"{by_method.iloc[0] / total * 100:.1f}% of all payments."),
    ("📅", "Busiest month",
     f"{by_month.idxmax()} had the most payments: PKR {by_month.max():,.0f}."),
    ("💰", "Typical payment",
     f"The median payment is PKR {median:,.0f}. "
     f"The largest is PKR {biggest:,.0f}."),
    ("🚨", "Outliers and fraud flags",
     f"{n_outliers} unusually large payments and {n_fraud} payments "
     f"flagged as possible fraud."),
    ("🛡️", "Highest fraud-flag rate",
     (f"{fraud_rate.index[0]} has the highest share of flagged payments "
      f"({fraud_rate.iloc[0]:.2f}%)." if n_fraud > 0
      else "No payments are flagged as fraud in this selection.")),
    ("🗓️", "Busiest weekday",
     f"{weekday_counts.index[0]} has the most payments "
     f"({weekday_counts.iloc[0]:,})."),
    ("⏰", "Peak hour",
     f"Most payments happen around {hour_counts.index[0]:02d}:00 "
     f"({hour_counts.iloc[0]:,} payments)."),
    ("💎", "Biggest average payment",
     f"{avg_by_method.index[0]} has the highest average payment: "
     f"PKR {avg_by_method.iloc[0]:,.0f}."),
    ("📈", "Outliers carry the money",
     f"Only {n_outliers} large payments make up "
     f"{outlier_share:.1f}% of the total amount."),
]

# Add a year comparison only if both years are in the selection
if len(by_year) >= 2:
    first_year, last_year = by_year.index[0], by_year.index[-1]
    change = (by_year.iloc[-1] - by_year.iloc[0]) / by_year.iloc[0] * 100
    findings.append(
        ("📊", f"{last_year} vs {first_year}",
         f"Total payments changed by {change:+.1f}% "
         f"(PKR {by_year.iloc[-1]:,.0f} vs PKR {by_year.iloc[0]:,.0f}).")
    )

left, right = st.columns(2)
for i, (icon, title, text) in enumerate(findings):
    with (left if i % 2 == 0 else right):
        finding(icon, title, text, COLORS[i % len(COLORS)])
col_a, col_b = st.columns(2)

with col_a:
    st.subheader("Total amount by payment method")
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.bar(by_method.index, by_method.values,
           color=COLORS[:len(by_method)])
    ax.set_ylabel("Total Amount (PKR)")
    plt.xticks(rotation=30)
    style_chart(fig, ax)
    fig.tight_layout()
    st.pyplot(fig)

with col_b:
    st.subheader("Total payments per month")
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.plot(by_month.index, by_month.values, color=COLORS[1],
            marker="o", linewidth=2.5)
    ax.fill_between(by_month.index, by_month.values, color=COLORS[1], alpha=0.2)
    ax.set_ylabel("Total Amount (PKR)")
    ax.set_xticks(range(0, len(by_month), 3))
    ax.set_xticklabels(by_month.index[::3], rotation=45)
    style_chart(fig, ax)
    fig.tight_layout()
    st.pyplot(fig)

st.subheader("Distribution of payment amounts")
fig, ax = plt.subplots(figsize=(12, 4))
ax.hist(view["amount_pkr"], bins=40, color=COLORS[2], edgecolor=BG)
ax.axvline(median, color=COLORS[0], linestyle="--", linewidth=2,
           label=f"Median: PKR {median:,.0f}")
ax.set_xlabel("Amount (PKR)")
ax.set_ylabel("Number of payments")
ax.legend(facecolor=PANEL, labelcolor=TEXT)
style_chart(fig, ax)
fig.tight_layout()
st.pyplot(fig)

# ---- Summary report download ----
summary = by_method.reset_index()
summary.columns = ["method", "total_amount_pkr"]
st.download_button("⬇️ Download summary report (CSV)",
                   summary.to_csv(index=False),
                   file_name="summary_report.csv")