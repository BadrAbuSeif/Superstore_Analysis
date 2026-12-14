from pathlib import Path
import pandas as pd

folder = Path(__file__).parent
df = pd.read_csv(folder / "train.csv")

# 1) مين الصفوف اللي ناقصها Postal Code؟
missing = df[df["Postal Code"].isna()]
print(missing[["City", "State"]].value_counts())

# 2) التكرار من غير Row ID
cols = df.columns.drop("Row ID")
print("Duplicates without Row ID:", df.duplicated(subset=cols).sum())
df = df.drop_duplicates(subset=cols)

# 3) الرقم البريدي كود مش رقم، فنخليه نص من 5 خانات
df["Postal Code"] = df["Postal Code"].astype("Int64").astype("string").str.zfill(5)

# 4) نملأ الناقص لمدينة Burlington في Vermont
mask = (df["City"] == "Burlington") & (df["State"] == "Vermont")
df.loc[mask, "Postal Code"] = df.loc[mask, "Postal Code"].fillna("05401")

# 5) التواريخ: يوم/شهر/سنة
for col in ["Order Date", "Ship Date"]:
    df[col] = pd.to_datetime(df[col], format="%d/%m/%Y")

print("Missing Postal Code:", df["Postal Code"].isna().sum())
print(df[["Order Date", "Ship Date"]].dtypes)

df.to_csv(folder / "superstore_clean.csv", index=False)
print("Saved:", df.shape)