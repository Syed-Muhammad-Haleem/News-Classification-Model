import pandas as pd

def analyze_data(df):

    # Checks the datatypes
    print("=============================DATAFRAME ANALYSIS=========================================")
    print("\n\nData Types:\n ")
    print(df.dtypes)

    # Checks the Null Values
    print(("\nNull Values:\n "))
    print(df.isnull().sum())

    # Checks the nuuber of rows and columns
    print("\n Number of Rows and Columns:\n ")
    print(df.shape)


    # Print the Info of the dataframe
    print("\n Dataframe Info:\n ")
    print(df.info())
    print(("\n=============================ANALYSIS CLOSED==========================================\n"))
