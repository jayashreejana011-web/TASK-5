import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('cleaned_sales_data.csv')
print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())

df["Revenue"].hist()
plt.show()