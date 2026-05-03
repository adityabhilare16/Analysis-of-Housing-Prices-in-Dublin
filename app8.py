import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("🏠 Dublin Housing Market Dashboard")

# Load data
import pandas as pd

url = "https://drive.google.com/uc?id=1mGPnbQPK6jvf2A26VVSLz6kS7MS2j6fX"
df = pd.read_csv(url)
df["Description of Property"].unique()
df["Description of Property"] = df["Description of Property"].str.lower()

df.loc[
    df["Description of Property"].str.contains("new", na=False) | 
    df["Description of Property"].str.contains("nua", na=False),
    "Description of Property"
] = "New"

df.loc[
    df["Description of Property"].str.contains("second", na=False) | 
    df["Description of Property"].str.contains("atháimhe", na=False),
    "Description of Property"
] = "Second-Hand"

# Clean (remove outliers)
df_filtered = df[df["Price"] < 2000000]

# Convert date
df_filtered["Date of Sale"] = pd.to_datetime(df_filtered["Date of Sale"])

# -------------------------
# GRAPH 1: Price Distribution
# -------------------------
st.subheader("📊 Price Distribution")

fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(df_filtered["Price"], bins=50)
mean_price = df_filtered["Price"].mean()
ax.axvline(mean_price, linestyle="dashed")
ax.text(mean_price, 0, f"Mean: €{int(mean_price):,}", rotation=90)
ax.set_title("Distribution of House Prices in Dublin (Under €2M)", fontsize=14)
ax.set_xlabel("Price (€)", fontsize=12)
ax.set_ylabel("Number of Properties", fontsize=12)
ax.ticklabel_format(style="plain", axis="x")
ax.grid(True, linestyle="--", alpha=0.6)

st.pyplot(fig)


# -------------------------
# GRAPH 2: Avg Price by Postcode
# -------------------------
st.subheader("📍 Average Price by Postal Code")
df_filtered["Postal Code"] = df_filtered["Postal Code"].str.replace(
    r"Baile\s*Átha\s*Cliath", "Dublin", regex=True
)
# Fix all variations of "Baile Átha Cliath" (including broken encoding)
df_filtered["Postal Code"] = df_filtered["Postal Code"].str.replace(
    r"Baile.*?Cliath", "Dublin", regex=True
)
postcode_price = df_filtered.groupby("Postal Code")["Price"].mean().sort_values()

st.bar_chart(postcode_price)


# -------------------------
# GRAPH 3: Property Type
# -------------------------
st.subheader("🏠 Price by Property Type")

type_price = df_filtered.groupby("Description of Property")["Price"].mean()

st.bar_chart(type_price)


# -------------------------
# GRAPH 4: Price Trend Over Time
# -------------------------
st.subheader("📅 Price Trend Over Time")
trend = df_filtered.groupby(df_filtered["Date of Sale"].dt.year)["Price"].mean()

trend.index = trend.index.astype(str)

st.line_chart(trend)


# -------------------------
# INSIGHTS (VERY IMPORTANT)
# -------------------------
st.subheader("📌 Key Insights")

st.write("i. Most houses fall between €200k–€500k.")
st.write("ii. Prices vary significantly if we look at the postal code.")
st.write("iii. From the analysis, it is observed that second hand homes are slightly more expensive than the new ones. Though, the difference is not that big.")
st.write("iv. If we look at the average prices by postcode graph, we observe that areas like Dublin 10, 11, 12, 17, 20, 22 and 24 have lower prices. This is probably becuase these areas are far away from the city centre, whereas other areas are comparatively more costly. ")
st.write("v. Over time, the housing rent prices are increasing .")