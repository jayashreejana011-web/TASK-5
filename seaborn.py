import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
df = pd.read_csv('cleaned_sales_data.csv')
sns.scatterplot(data=df,x="customerid",y="sales ")
plt.show()