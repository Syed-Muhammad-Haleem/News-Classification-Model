import pandas as pd

def manage_strings(df):

    df["Title"]=df["Title"].str.strip()
    df["URL"]=df["URL"].str.strip()
    df["Description"]=df["Description"].str.strip()
    df["Content"]=df["Content"].str.strip()

    return df