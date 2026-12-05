import pandas as pd


def save_dataframe(df,name):
    df.to_csv(f"data/processed_data/{name}.csv",index=False)
    print("File Cleaned And Saved Successfully")