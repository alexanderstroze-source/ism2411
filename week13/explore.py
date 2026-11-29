# Self-assessment
# 1. A boolean filter checks a condition for each row. For example, checking
#    whether the region is South keeps each South order and skips the others.
# 2. df["revenue"] returns a Series. df[["revenue"]] returns a one-column
#    DataFrame. This matters when a function expects a table or when you need
#    a column-level operation such as checking .columns.
# 3. I would choose pandas because I can run the same analysis on next
#    month's sales file without repeating the filters and formulas by hand.

import pandas as pd

# 1. Load and inspect the orders.
df = pd.read_csv("data/retail_sales.csv")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# 2. Filter by region.
south = df[df["region"] == "South"]
print("South orders:", len(south))
print(south.head())

# 3. Find the five highest-revenue orders.
print(df.sort_values("revenue", ascending=False).head(5))

# 4. Find South orders with revenue above $1,000.
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print("South orders above $1,000:", len(big_south))
print(big_south.head())

# 5. Calculate the per-unit price for each order and the mean across orders.
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print("Mean per-unit price:", df["per_unit"].mean())

# 6. Show distinct regions and the number of orders in each.
print(df["region"].unique())
print(df["region"].value_counts())

# 7. Select the three columns needed for a smaller table.
sales = df[["region", "product", "revenue"]]
print("Selected columns shape:", sales.shape)

# 8. Save the explored data without the pandas row index.
df.to_csv("data/explored.csv", index=False)
