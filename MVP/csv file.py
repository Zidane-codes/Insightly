import pandas as pd
import matplotlib as pt

path="Z:\Projects\First project\Data files\Screen time.csv"

data=pd.read_csv(path)

print(f'Dataset loaded. \nThere are {data.shape[0]} rows and {data.shape[1]} columns.')
print('\nThe first 5 records are\n',data.head())
print('\nThe last 5 records are\n', data.tail())
print("\nThe summary of the dataset is",data.info())
print("\nThe description of the dataset is\n",data.describe())
print("\nThe number of null values in the dataset is\n",data.isnull().sum())

