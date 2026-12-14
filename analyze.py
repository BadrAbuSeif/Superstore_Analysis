from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).parent
df = pd.read_csv(folder / "superstore_clean.csv",
                 parse_dates=["Order Date", "Ship Date"],
                 dtype={"Postal Code": str})

yearly = df.groupby(df["Order Date"].dt.year)["Sales"].sum()
monthly = df.groupby(df["Order Date"].dt.month)["Sales"].sum()
category = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
region = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
top_products = df.groupby("Product Name")["Sales"].sum().nlargest(10)

for title, data in [("Yearly", yearly), ("Monthly", monthly),
                    ("Category", category), ("Region", region),
                    ("Top 10 Products", top_products)]:
    print(f"\n--- {title} ---\n{data.round(2)}")

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
yearly.plot(kind="bar", ax=axes[0, 0], title="Sales by Year")
monthly.plot(marker="o", ax=axes[0, 1], title="Sales by Month (all years)")
category.plot(kind="bar", ax=axes[1, 0], title="Sales by Category")
region.plot(kind="bar", ax=axes[1, 1], title="Sales by Region")

plt.tight_layout()
plt.savefig(folder / "sales_dashboard.png", dpi=150)
plt.show()