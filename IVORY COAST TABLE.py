import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from tabulate import tabulate

df = pd.read_csv( "FAOSTAT_data_7-23-2022.csv")

print(df.head())
print(df.columns)
df= pd.read_csv( "FAOSTAT_data_7-23-2022.csv", usecols=['Year','Area','Value','Item'])
df =df[df['Area']=='Cote d Ivore']
print(tabulate(df, headers="keys", tablefmt='grid'))

