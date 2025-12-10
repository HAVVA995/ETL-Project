import pandas as pd
from ETL import transform
from ETL import load

def main():
    print("Starting ETL Process.....")

    # Step1: Extract
    df=pd.read_csv("data\sales.csv")

    # Step2: Transform
    transform.clean(df)

    # Step3: Load
    load.loaded()

    print("ETL Process completed Successfully!")

if __name__== "__main__":
        main()   