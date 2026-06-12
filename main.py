import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Ensure output directory exists
output_dir = Path("Outputs")
output_dir.mkdir(exist_ok=True)

# =========================
# 1. LOAD DATA
# =========================
trades = pd.read_csv("data/historical_data.csv")
sentiment = pd.read_csv("data/fear_greed_index.csv")

print("Trades shape:", trades.shape)
print("Sentiment shape:", sentiment.shape)

# =========================
# 2. CLEAN SENTIMENT DATES
# =========================
sentiment["date"] = pd.to_datetime(
    sentiment["date"],
    errors="coerce"
).dt.date

# =========================
# 3. CLEAN TRADE TIMESTAMPS
# =========================
trades["Timestamp"] = pd.to_numeric(
    trades["Timestamp"],
    errors="coerce"
)

# Your sample values (~1.73e12) are milliseconds
trades["date"] = pd.to_datetime(
    trades["Timestamp"],
    unit="ms",
    errors="coerce"
).dt.date

# =========================
# 4. DATA DIAGNOSTICS
# =========================
print("\n=== TRADE DATE INFO ===")
print("Unique trade dates:", trades["date"].nunique())
print("Min trade date:", trades["date"].min())
print("Max trade date:", trades["date"].max())

print("\nTop 20 trade dates by count:")
print(trades["date"].value_counts().head(20))

print("\n=== SENTIMENT DATE INFO ===")
print("Unique sentiment dates:", sentiment["date"].nunique())
print("Min sentiment date:", sentiment["date"].min())
print("Max sentiment date:", sentiment["date"].max())

# =========================
# 5. DAILY AGGREGATION
# =========================
daily_trades = trades.groupby("date").agg(
    total_pnl=("Closed PnL", "sum"),
    total_volume=("Size USD", "sum"),
    trade_count=("Trade ID", "count"),
    avg_fee=("Fee", "mean"),
    avg_leverage=("Start Position", "mean")
).reset_index()

print("\nDaily trade rows:", len(daily_trades))

# =========================
# 6. OVERLAP CHECK
# =========================
trade_dates = set(daily_trades["date"])
sentiment_dates = set(sentiment["date"])

overlap = trade_dates.intersection(sentiment_dates)

print("\n=== OVERLAP INFO ===")
print("Trade dates:", len(trade_dates))
print("Sentiment dates:", len(sentiment_dates))
print("Overlap dates:", len(overlap))

print("\nFirst 20 overlap dates:")
print(sorted(list(overlap))[:20])

# =========================
# 7. MERGE
# =========================
merged = pd.merge(
    daily_trades,
    sentiment,
    on="date",
    how="inner"
)

print("\nMerged shape:", merged.shape)

if merged.empty:
    print("\nNO OVERLAP FOUND")
    print("Check diagnostics above.")
    exit()

print("\nMerged sample:")
print(merged.head())

# =========================
# 8. ANALYSIS
# =========================
avg_pnl = merged.groupby(
    "classification"
)["total_pnl"].mean()

avg_trades = merged.groupby(
    "classification"
)["trade_count"].mean()

print("\n--- AVG PnL BY SENTIMENT ---")
print(avg_pnl)

print("\n--- AVG TRADE COUNT BY SENTIMENT ---")
print(avg_trades)

# =========================
# 9. CHARTS
# =========================
plt.figure(figsize=(8, 5))
avg_pnl.plot(kind="bar")
plt.title("Average PnL by Market Sentiment")
plt.ylabel("Average PnL")
plt.tight_layout()
output_png = output_dir / "pnl_by_sentiment.png"
plt.savefig(output_png)
print(f"Saved chart: {output_png}")
plt.show()

plt.figure(figsize=(8, 5))
avg_trades.plot(kind="bar")
plt.title("Average Trade Count by Market Sentiment")
plt.ylabel("Average Trade Count")
plt.tight_layout()
output_png_trades = output_dir / "trades_by_sentiment.png"
plt.savefig(output_png_trades)
print(f"Saved chart: {output_png_trades}")
plt.show()

print("\nAnalysis complete.")