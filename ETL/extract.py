import pandas as pd

def extract(path):
    df1=pd.read_csv(path)
    return df1
df1=extract("data\sales.csv")
print(df1)