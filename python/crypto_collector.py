import requests
import pandas as pd
from datetime import datetime
import os

# ─────────────────────────────────────────────
# 📁 FILE PATH — update to your local path
# ─────────────────────────────────────────────
file_name = r"your path"

# ─────────────────────────────────────────────
# 🌐 API CONFIG
# ─────────────────────────────────────────────
url = "https://api.coingecko.com/api/v3/coins/markets"

params = {
    "vs_currency": "usd",
    "order": "market_cap_desc",
    "per_page": 10,
    "page": 1
}

# ─────────────────────────────────────────────
# 🔄 API REQUEST
# ─────────────────────────────────────────────
response = requests.get(url, params=params)

if response.status_code != 200:
    print(f"API Error: {response.status_code}")
    exit()

data = response.json()

# ─────────────────────────────────────────────
# 📊 BUILD DATAFRAME
# ─────────────────────────────────────────────
df = pd.DataFrame(data)

# ✅ Added high_24h and low_24h
df = df[[
    "name",
    "current_price",
    "market_cap",
    "total_volume",
    "price_change_percentage_24h",
    "high_24h",
    "low_24h"
]]

df = df.dropna()

# ─────────────────────────────────────────────
# ⏱️ TIMESTAMP
# ─────────────────────────────────────────────
df["date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# ─────────────────────────────────────────────
# 📈 RANKING — by 24h change
# ─────────────────────────────────────────────
df = df.sort_values(by="price_change_percentage_24h", ascending=False)
df["rank"] = range(1, len(df) + 1)

# ─────────────────────────────────────────────
# 🔥 TRADING SIGNAL
# ─────────────────────────────────────────────
df["signal"] = df["price_change_percentage_24h"].apply(
    lambda x: "BUY" if x > 1 else "SELL" if x < -1 else "HOLD"
)

# ─────────────────────────────────────────────
# 📊 PERFORMANCE CATEGORY
# ─────────────────────────────────────────────
df["performance"] = df["price_change_percentage_24h"].apply(
    lambda x: "High Growth" if x > 5 else "Stable" if x >= 0 else "Decline"
)

# ─────────────────────────────────────────────
# 💰 MARKET CAP IN MILLIONS
# ─────────────────────────────────────────────
df["market_cap_millions"] = df["market_cap"] / 1_000_000

# ─────────────────────────────────────────────
# ✅ NEW — Price range 24h (spread)
# Useful for volatility reading in Power BI
# ─────────────────────────────────────────────
df["price_range_24h"] = df["high_24h"] - df["low_24h"]

# ─────────────────────────────────────────────
# 🏆 TOP MOVERS SUMMARY
# ─────────────────────────────────────────────
top_gainers = df.nlargest(3, "price_change_percentage_24h")
top_losers  = df.nsmallest(3, "price_change_percentage_24h")

print("=" * 45)
print(f"Snapshot: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=" * 45)
print("Top Gainers:")
print(top_gainers[["name", "current_price", "high_24h", "low_24h", "price_change_percentage_24h"]].to_string(index=False))
print("\nTop Losers:")
print(top_losers[["name", "current_price", "high_24h", "low_24h", "price_change_percentage_24h"]].to_string(index=False))
print("=" * 45)

# ─────────────────────────────────────────────
# 💾 SAVE TO CSV (append mode)
# ─────────────────────────────────────────────
if not os.path.exists(file_name):
    df.to_csv(file_name, mode="w", header=True, index=False)
    print("✅ New file created and data saved.")
else:
    df.to_csv(file_name, mode="a", header=False, index=False)
    print("✅ Data appended successfully.")