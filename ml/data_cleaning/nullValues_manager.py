import pandas as pd


def manage_null_values(df):
    df=df.dropna(subset=["Content"])
    return df