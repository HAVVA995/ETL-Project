# 1.ETL Project - Python to SQL Server

This project demonstrates a simple ETL (Extract, Tranform, Load)pipline using Python, Pandas and SQLAlchemy to load cleaned data into Microsoft SQL Server.

# 2.Folder Structure

ETLSQLSERVER

> data

     -sales.csv
     -sales_cleaned.csv

> ETL

     -extract.py
     -tranform.py
     -load.py

> main.py
> README.md
> requirements.txt

# 3.ETL Steps

1.Extract : Read raw data from `sales.csv`.
2.Transform: Clean the data (remove nulls,duplicates) and save as `sales_cleaned.csv`.
3.Load : Push cleaned data to SQL Server table `SalesData`.

# 4.How to Run

python main.py

# 5.System Requirements

1.Python 3.12
2.SQL Server (local or remote)
3.ODBC Driver 17 for SQL Server

# 6.Installation

pip install -r requirements.txt
