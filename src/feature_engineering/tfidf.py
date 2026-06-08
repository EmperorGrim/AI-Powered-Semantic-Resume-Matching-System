from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

df = pd.read_csv("data/processed/cleaned_resumes.csv")

df["processed_text"] = df["processed_text"].fillna("")

tfidf = TfidfVectorizer(
    max_features = 5000 
)
 
x = tfidf.fit_transform(df["processed_text"])

feature_names = tfidf.get_feature_names_out()

tfidf_df = pd.DataFrame(
    x.toarray(),
    columns = feature_names 
)

tfidf_df.to_csv("data/processed/tfidf_features.csv",index=False)

print("extraction completed")