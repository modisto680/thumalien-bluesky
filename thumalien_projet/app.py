import streamlit as st
from pymongo import MongoClient
import pandas as pd

st.title("📰 Thumalien - Fake News Detector")

@st.cache_data
def load_data():
    client = MongoClient("mongodb://localhost:27017/")
    db = client["thumalien"]
    return pd.DataFrame(list(db.classified_posts.find()))

df = load_data()
if not df.empty:
    st.dataframe(df)
    st.bar_chart(df["prediction"].value_counts())
else:
    st.info("🔄 Lancez `kedro run` pour remplir les données")
