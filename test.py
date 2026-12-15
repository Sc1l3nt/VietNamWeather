import pandas as pd
path= 'Data/raw_data'
name1='weather_2021.csv'

df1=pd.read_csv(f'{path}/{name1}')
print(df1.isna().sum())