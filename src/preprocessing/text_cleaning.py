import re 
import pandas as pd
import nltk 
import spacy 
from nltk.corpus import stopwords 

nltk.download("stopwords")
nlp = spacy.load("en_core_web_sm")
stop_words = set(stopwords.words("english"))

df = pd.read_csv(
    "data/extracted_text/raw_resume_text.csv"
)

def clean_text(text):
    text = text.lower()

    text = re.sub(r'\d{10,15}',' ', text)
    text = re.sub(r'\dS+@\S+',' ', text)
    text = re.sub(r'http\S+|www\S+',' ',text)
    text = re.sub(r'[^a-zA-z\s]',' ', text)
    text = re.sub(r'\s+',' ',text).strip()

    return text

def preprocess_text(text):
    doc = nlp(text)
    tokens = []

    for token in doc:
        if token.text not in stop_words and not token.is_punct:
            tokens.append(token.lemma_)

    return " ".join(tokens)

df["cleaned_text"] = df["resume_text"].apply(clean_text)
df["processed_text"] = df["cleaned_text"].apply(preprocess_text)

df.to_csv("data/processed/cleaned_resumes.csv",index = False)

print("Cleaning completed successfully!")