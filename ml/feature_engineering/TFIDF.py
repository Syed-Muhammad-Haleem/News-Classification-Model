from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

vectorizer=TfidfVectorizer()

df=pd.read_csv("data/processed_data/ARY News.csv")

documents=df["Content"].values.fillna("")

