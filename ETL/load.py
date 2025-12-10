import pandas as pd
import sqlalchemy

def loaded():
    df=pd.read_csv(r'data\sales_cleaned.csv')
   
    server='localhost\\SQLEXPRESS'
    database='master'
    username='kathija'
    password='786'

    connection=f'mssql+pyodbc://{username}:{password}@{server}/{database}?driver=ODBC+Driver+17+for+SQL+Server'

    engin=sqlalchemy.create_engine(connection)

    df.to_sql('SalesData',engin,if_exists='replace',index=False)

    print('success')

loaded()