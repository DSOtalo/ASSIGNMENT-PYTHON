import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv("FAOSTAT_data_7-23-2022.csv", usecols=['Year', 'Area', 'Value', 'Item'])


df = df[df['Area'] == 'Cote d Ivore']


df = df[df['Item'] == 'Cocoa, beans']


df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
df['Value'] = pd.to_numeric(df['Value'], errors='coerce')


df = df.dropna(subset=['Year', 'Value'])


df = df.sort_values(by='Year')


plt.figure(figsize=(10, 6))
plt.scatter(data=df, x='Year', y='Value', marker='o')
plt.title('Yearly Yield of Cocoa in Cote d Ivore')
plt.show()
