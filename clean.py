# Nathaniel Lencse - Lab 14

# Reflection Questions

# 1. Filling a msising value feels most ambiguous to me. The estimated quanitiy goes directly into the revenue calculation. On real data, I would check the original invoice or shipment record first. If I could not find it, I would look at typical quanities for that product. 
# 2. Yes. My comments explain why an order needs an ID and date, why I used the mean for the missing quantities, and why returns should stay in the data while the 9,999 placeholders are removed. 
# 3. I was suprised that the maximum quanitity was 9,999. I would have expected a more reasonable number like 100 or 1,000. I was also surprised that the median revenue was only $3, which is very low compared to the maximum of $9,999.

# Exercise 1: Inspect the CSV

import pandas as pd

df = pd.read_csv("data/messy_sales.csv")
df.info()
print(df.isnull().sum())

# Observations

# Order ID is missing from some of the rows
# Order Dates is missing from some of the rows
# Quantity Sold is missing from many of the rows
# Unit Price is stored as text (str) instead of a number 

# Exercise 2: Standardize the column names

df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())

# Exercise 3: Handle Missing Values

print("Before dropping rows:", df.shape)

# An order ID identifies as a sale, and a date places it in a reporting period. 

df = df.dropna(subset=["order_id", "order_date"])

print("After dropping rows:", df.shape)

# Only a small share of orders are missing a quanitity, so use the mean of the recorded quantities to estimate those values. 

df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

print(df[["order_id", "order_date", "quantity_sold"]].isnull().sum())

# Exercise 4: Fix Data Types and Caculate Revenue

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Dates converted to NaT:", df["order_date"].isnull().sum())

# Remove Currency Symbols and Commas so prices can be used in calculations

df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False)
df["unit_price"] = df["unit_price"].astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

# Exercise 5: Remove Duplicates

duplicate_count = df.duplicated().sum()
print("Number of duplicate rows:", duplicate_count)

# Repeated rows would count the same sale twice in revenue totals

if duplicate_count > 0:
    df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

# Describe the data

print(df.describe())

# The minimum revnuew is -$3,268. This can happen when a customer gets a refund, so keep negative revenue to reflect the money returned. 

# The maximum revenue is $9,999, while the median is only 3. 
# A quantity of 9,999 is a data entry placeholder that inflates sales totals

df = df[df["quantity_sold"] != 9999]

print("Shape after removing placeholder quantities:", df.shape)

# Exercise 7 - Save and verify the cleaned CSV data. 

df.to_csv("data/clean_sales.csv", index=False)

print("\nReloaded normally:")
reloaded = pd.read_csv("data/clean_sales.csv")
reloaded.info()

print("\nReloaded with date parsing:")
reloaded_with_dates = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
reloaded_with_dates.info()
