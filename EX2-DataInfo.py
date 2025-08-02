import pandas as pd

df = pd.read_csv("Sample - Superstore.csv", encoding='ISO-8859-1')
print(df.info())
print(df.head())
print(df.tail())
print(df.describe())
print(df.columns)
print(df.describe(include='object'))
print(df.isnull().sum())
print(df.shape)
