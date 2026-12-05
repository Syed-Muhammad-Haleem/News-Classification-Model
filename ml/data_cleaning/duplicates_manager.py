import pandas as pd

def manages_duplicates(df):
     df=df.drop_duplicates()
     return df


