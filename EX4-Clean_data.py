import pandas as pd
import numpy as np


df = pd.read_csv("Dirty_Superstore.csv", encoding='ISO-8859-1')

print("BEFORE CLEANING")
print(df.dtypes)
print("Shape:", df.shape)
print(df.isnull().sum())
print("-" * 50)
df = df.drop_duplicates()
print("After removing duplicates, shape:", df.shape)

def char_finder(data_frame, series_name):
    cnt = 0
    print(f"Scanning column '{series_name}' for non-numeric values:")
    for row in data_frame[series_name]:
        try:
            float(row)
        except ValueError:
            print(f" -> {row} at row {cnt}")
        cnt += 1

def char_fixer(data_frame, series_name):
    cnt = 0
    print(f"Fixing numeric column '{series_name}':")
    rows_to_drop = []
    for row in data_frame[series_name]:
        try:
            float(row)
        except ValueError:
            rows_to_drop.append(cnt)
        cnt += 1
    data_frame.drop(rows_to_drop, inplace=True)
    data_frame[series_name] = data_frame[series_name].astype('float64', errors='raise')
    data_frame.reset_index(drop=True, inplace=True)


numeric_cols = ['Row ID', 'Postal Code', 'Sales', 'Quantity', 'Discount', 'Profit']
for col in numeric_cols:
    char_finder(df, col)
    char_fixer(df, col)


def num_finder(data_frame, series_name):
    cnt = 0
    print(f"Scanning string column '{series_name}' for accidental numbers:")
    for row in data_frame[series_name]:
        if is_number(row):
            print(f" -> {row} at row {cnt}")
        cnt += 1

def is_number(val):
    try:
        if pd.isna(val):
            return False
        float(val)
        return True
    except:
        return False

def num_fixer(data_frame, series_name):
    print(f"Fixing string column '{series_name}':")
    mask_numeric_like = data_frame[series_name].apply(is_number)
    print(f" -> Dropping {mask_numeric_like.sum()} rows where '{series_name}' has numeric-like values.")
    data_frame.drop(data_frame[mask_numeric_like].index, inplace=True)
    data_frame[series_name] = data_frame[series_name].astype('string')
    data_frame.reset_index(drop=True, inplace=True)



string_cols = ['Order ID', 'Order Date', 'Ship Date', 'Ship Mode',
               'Customer ID', 'Customer Name', 'Segment', 'Country',
               'City', 'State', 'Region', 'Product ID', 'Category',
               'Sub-Category', 'Product Name']

for col in string_cols:
    num_finder(df, col)
    num_fixer(df, col)
print("NaNs remaining by column:")
print(df.isnull().sum())
df = df.dropna()
print("After dropping NaNs, shape:", df.shape)
print("AFTER CLEANING")
print(df.dtypes)
print(df.isnull().sum())
print("Final shape:", df.shape)
df.to_csv("Cleaned_Superstore.csv", index=False)
print("Cleaned dataset saved as Cleaned_Superstore.csv")
