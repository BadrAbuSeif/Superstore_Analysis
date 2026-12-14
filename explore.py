from pathlib import Path
import pandas as pd

file = Path(__file__).parent / "train.csv"
df = pd.read_csv(file)

print("Shape:", df.shape)
print("\nFirst 5 rows:\n", df.head())
print("\nInfo:")
df.info()
print("\nMissing values:\n", df.isna().sum())
print("\nDuplicated rows:", df.duplicated().sum())
print("\nSales summary:\n", df["Sales"].describe())