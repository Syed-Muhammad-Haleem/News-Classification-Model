import pandas as pd

def manage_dataTypes(df):

    df["Title"]=df["Title"].astype(str)
    df["Description"]=df["Description"].astype(str)
    df["URL"]=df["URL"].astype(str)
    df["Content"]=df["Content"].astype(str)
    df["Published_Time"]=pd.to_datetime(df["Published_Time"],errors="coerce",utc=True)
    return df
    