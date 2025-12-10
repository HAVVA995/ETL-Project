import pandas as pd

def clean(df):
    df=df.dropna()
    return df

df=pd.read_csv(r'data\sales.csv')
cleaned=clean(df)
cleaned.to_csv(r'data\sales_cleaned.csv',index=False)
print(cleaned)

