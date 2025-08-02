import pandas as pd
from numpy import random


df = pd.read_csv("../FinalProject/Sample - Superstore.csv", encoding='ISO-8859-1')

print("Missing values before:")
print(df.isnull().sum())
print("-" * 50)


num_of_bad_inputs = 200
rows, cols = df.shape

print(f"Making {num_of_bad_inputs} random cells None...")
for _ in range(num_of_bad_inputs):
    row = random.randint(0, rows)
    col = random.randint(0, cols)
    col_name = df.columns[col]
    old_value = df.iat[row, col]
    df.iat[row, col] = None
    print(f" -> Set df.at[{row}, '{col_name}']: {old_value} -> None")

print("-" * 50)


num_of_duplicates = int(0.05 * rows)  # 5% duplicates
duplicates = df.sample(num_of_duplicates, replace=True)
print(f"Duplicating {num_of_duplicates} rows at original indices: {list(duplicates.index)}")
df = pd.concat([df, duplicates], ignore_index=True)
print("-" * 50)


for col in df.columns:
    # If numeric -> insert strings
    if pd.api.types.is_numeric_dtype(df[col]):
        indices = random.choice(df.index, size=5, replace=False)
        print(f"Inserting strings into numeric column '{col}' at rows:")
        for idx in indices:
            old_value = df.at[idx, col]
            df.at[idx, col] = 'wrong_type'
            print(f" -> df.at[{idx}, '{col}']: {old_value} -> 'wrong_type'")
    else:
        # If not numeric, force insert numbers
        try:
            pd.to_numeric(df[col])
            # If conversion succeeds, it's probably disguised numerics
            continue
        except:
            indices = random.choice(df.index, size=5, replace=False)
            print(f"Inserting numbers into text column '{col}' at rows:")
            for idx in indices:
                old_value = df.at[idx, col]
                df.at[idx, col] = 99999.99
                print(f" -> df.at[{idx}, '{col}']: {old_value} -> 99999.99'")

print("-" * 50)
print("Missing values after making dirty:")
print(df.isnull().sum())

print("Dirty dataset created and saved as Dirty_Superstore.csv")
df.to_csv("Dirty_Superstore.csv", index=False)
