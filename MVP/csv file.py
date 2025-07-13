import pandas as pd
import matplotlib as pt

path="Z:\Projects\First project\Data files\Screen time.csv"

data=pd.read_csv(path)

print(f'Dataset loaded. \nThere are {data.shape[0]} rows and {data.shape[1]} columns.')
"""print('The first 5 records are\n',data.head())
print('The last 5 records are\n', data.tail())
"""
print(data.info())
print(data.describe())
print(data.isnull().sum())


