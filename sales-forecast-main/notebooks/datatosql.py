import pandas as pd
import sqlite3
from datetime import timedelta

# STEP 1: Load the data
df = pd.read_csv("../data/data.csv", parse_dates=["InvoiceDate"], encoding="ISO-8859-1")

# Clean: remove nulls and negative/zero values
df = df[df["CustomerID"].notnull()]
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

# Add TotalPrice column
df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

# Snapshot date: 1 day after last transaction
snapshot_date = df["InvoiceDate"].max() + timedelta(days=1)

# STEP 2: RFM calculation
rfm = df.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (snapshot_date - x.max()).days,
    "InvoiceNo": "nunique",
    "TotalPrice": "sum"
}).reset_index()

rfm.columns = ["CustomerID", "Recency", "Frequency", "Monetary"]

# STEP 3: RFM scoring using quantiles
rfm["R_score"] = pd.qcut(rfm["Recency"], 4, labels=[4, 3, 2, 1]).astype(int)
rfm["F_score"] = pd.qcut(rfm["Frequency"].rank(method='first'), 4, labels=[1, 2, 3, 4]).astype(int)
rfm["M_score"] = pd.qcut(rfm["Monetary"], 4, labels=[1, 2, 3, 4]).astype(int)

rfm["RFM_Score"] = (
    rfm["R_score"].astype(str) +
    rfm["F_score"].astype(str) +
    rfm["M_score"].astype(str)
)

# STEP 4: Segment assignment
def segment_customer(df):
    if df["RFM_Score"] == "444":
        return "Champions"
    elif df["R_score"] == 4:
        return "New Customers"
    elif df["R_score"] >= 3 and df["F_score"] >= 3:
        return "Loyal"
    elif df["R_score"] >= 3 and df["M_score"] >= 3:
        return "Big Spenders"
    elif df["F_score"] >= 3:
        return "Frequent Buyers"
    else:
        return "At Risk"

rfm["Segment"] = rfm.apply(segment_customer, axis=1)

conn = sqlite3.connect("../sql/sales.db")

df.to_sql("cleaned_data", conn, if_exists="replace", index=False)

rfm.to_sql("rfm", conn, if_exists="replace", index=False)

conn.commit()
conn.close()

print(" Cleaned data saved to 'cleaned_data' table.")
print(" RFM data saved to 'rfm' table in 'sales.db'.\n")
print(" Segment Distribution:")
print(rfm["Segment"].value_counts())
print("\n Preview of RFM Table:")
print(rfm.head())