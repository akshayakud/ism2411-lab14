import pandas as pd
# Data quality issues:
# 1. Customer ID has 362 missing values.
# 2. Region has 111 missing values.
# 3. Unit Price is stored as text instead of a numeric type.
# Reflections:
#
# 1. Missing customer IDs and regions were ambiguous.
# I would need the original customer records to know if
# those values could be recovered. I kept those rows.
#
# 2. My comments explain why I filled missing quantities
# with the mean, dropped rows missing order IDs or dates,
# and removed the 9999 placeholder values.
#
# 3. The most unexpected observation was that unit_price
# had a minimum of -1774.99. This could indicate incorrect
# data entry or an unusual pricing adjustment.
# Exercise 1: Inspect the dataset
df = pd.read_csv("data/messy_sales.csv")
print("\nINITIAL DATASET INFO")
df.info()

print("\nINITIAL MISSING VALUES")
print(df.isnull().sum())
# Exercise 2: Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

print("\nUPDATED COLUMN NAMES")
print(df.columns.tolist())
# Exercise 3: Handle missing values
shape_before = df.shape
print("\nSHAPE BEFORE CLEANING")
print(shape_before)

# Fill missing quantity values with the mean.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

# Drop rows missing order IDs or dates.
df = df.dropna(subset=["order_id", "order_date"])

print("\nSHAPE AFTER CLEANING")
print(df.shape)
# Exercise 4: Convert data types
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

print("\nINVALID DATES")
print(df["order_date"].isna().sum())

df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False).str.replace(",", "", regex=False).astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
# Exercise 5: Remove duplicates
print("\nDUPLICATES BEFORE CLEANING")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("\nSHAPE AFTER REMOVING DUPLICATES")
print(df.shape)
print("\nDATA TYPES")
print(df.dtypes)
print("DATASET INFO")
df.info()

print("\nMISSING VALUES")
print(df.isnull().sum())
# Exercise 6: Analyze and remove placeholder values
print("\nDESCRIPTIVE STATISTICS")
print(df.describe())

# Check unusually high quantities and negative revenue from returns.
# Quantity 9999 is a placeholder, so remove those rows.
# The maximum revenue is $59,994, which may indicate an unusually large order.
# The minimum revenue is -$3,268, which could represent a large customer return.
df = df[df["quantity_sold"] != 9999]

print("\nSHAPE AFTER REMOVING PLACEHOLDERS")
print(df.shape)
# Exercise 7: Save and verify the cleaned dataset
df.to_csv("data/clean_sales.csv", index=False)

cleaned_df = pd.read_csv("data/clean_sales.csv")
print("\nSAVED DATASET INFO")
cleaned_df.info()

cleaned_df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print("\nORDER DATE DATA TYPE")
print(cleaned_df["order_date"].dtype)
