import pandas as pd
import numpy as np

df = pd.read_csv("data/movies.csv")

# =========================
# CLEANING
# =========================

df = df.dropna(subset=["gross","budget","score","rating","genre","year","votes"])
df = df[(df["budget"] > 0) & (df["gross"] > 0)]

q_low = df["gross"].quantile(0.01)
q_hi  = df["gross"].quantile(0.99)
df = df[(df["gross"] >= q_low) & (df["gross"] <= q_hi)]

# =========================
# TRANSFORMATION
# =========================

df["profit"] = df["gross"] - df["budget"]
df["gross_log"] = np.log(df["gross"])
df["budget_log"] = np.log(df["budget"])
df["decade"] = (df["year"] // 10) * 10

df.to_csv("data/movies_cleaned.csv", index=False)

print("movies_cleaned.csv berhasil dibuat")
