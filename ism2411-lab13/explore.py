#Reflection
# Boolean filters check every row in a table against True or False statement that you write. If I did region == south it would only keep the rows that have south = true
# df["revenue"] gives you a series or a single list of values and df[['revenue]] gives you a 2d table. This would include column headers. If you want to select multiple columns or want a full table this matters
# Excel can slow down on huge files and when you exceed 10k rows excel has a hard time keeping up and with python you can eliminate multiple click tasks and let you re run exact steps instantly.


# --- Exercise 1 ----
import pandas as pd

df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)


# --- Exercise 2 -----
south = df[df['region'] == 'South']
print(len(south))
print(south.head())

# --- Exercise 3 ----
top5 = df.sort_values('revenue', ascending=False).head(5)
print(top5)


# --- Exercise 4 ---
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print(len(big_south))
print(big_south.head())

# --- Exercise 5 ---- 
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print(df['per_unit'].mean())

# --- Exercise 6 ----
print(df['region'].unique())
print(df['region'].value_counts())

# --- Exercise 7: Select columns ---
small_df = df[['region', 'product', 'revenue']]
print(small_df.shape)

# --- Exercise 8: Save ---
df.to_csv('data/explored.csv', index=False)
