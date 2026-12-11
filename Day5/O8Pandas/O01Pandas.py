'''
what are pandas?
Pandas is a powerful data manipulation and analysis library for Python. 
It provides data structures like Series and DataFrame to efficiently handle and analyze structured data.
'''

# pip install pandas

import pandas as pd

# Creating a Series
s = pd.Series([1, 2, 3, 4, 5])
print("Series:\n", s)

# Creating a DataFrame
data = {'Name': ['Alice', 'Bob', 'Charlie'], 'Age': [25, 30, 35]}
df = pd.DataFrame(data)
print("DataFrame:\n", df)

# Accessing DataFrame columns
print("Names column:\n", df['Name'])
print("Ages column:\n", df['Age'])

# Accessing DataFrame rows
print("First row:\n", df.iloc[0])
print("Last row:\n", df.iloc[-1])
print("=" * 60)

# load json file data into pandas df

df_json = pd.read_json('cric.json')
print("DataFrame from JSON:\n", df_json)
print("=" * 60)
df_json.drop(columns=['country'], inplace=True)
print("DataFrame after dropping 'country' column:\n", df_json)
print("=" * 60)
# melt the dataframe ?  unpivoting the data from wide format to long format
df_melted = pd.melt(df_json, id_vars=['name'], value_vars=['fifties', 'hundreds'])
print("Melted DataFrame:\n", df_melted)
print("=" * 60)

# visualize the melted dataframe using seaborn
import seaborn as sns
import matplotlib.pyplot as plt
# install seaborn and matplotlib if not already installed
# pip install seaborn matplotlib

sns.barplot(x='name', y='value', hue='variable', data=df_melted)
# set the title and labels for the plot
plt.title("Cricketers' Fifties and Hundreds")
plt.xlabel("Name")
plt.ylabel("Count")
# set ticks for the x-axis
plt.xticks(rotation=45)
# set label angle for x-axis ticks
plt.show()