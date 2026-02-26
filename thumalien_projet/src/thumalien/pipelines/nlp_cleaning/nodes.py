import re, spacy
from pymongo import MongoClient

nlp = spacy.load("en_core_web_sm")

def clean_text(text):
    text = re.sub(r'http\S+|@\w+|#\w+', '', text)
    text = re.sub(r'[^\w\s]', '', text.lower())
    doc = nlp(text)
    return ' '.join([t.lemma_ for t in doc if not t.is_stop])

def process_posts():
    client = MongoClient("mongodb://localhost:27017/")
    db = client["thumalien"]
    raw = list(db.timeline.find())
    cleaned = [{"text": clean_text(p["post"]["record"]["text"])} for p in raw]
    db.cleaned_posts.insert_many(cleaned)
