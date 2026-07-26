import streamlit as st
import pandas as pd

from utils.preprocess import (
    case_folding,
    cleaning,
    remove_stopword,
    stemming
)

st.title("Preprocessing")

df = pd.read_excel("output/dataset_hasil.xlsx")

artikel = st.selectbox(
    "Pilih Artikel",
    df["Judul"]
)

row = df[df["Judul"] == artikel].iloc[0]

text = row["Isi"]

st.subheader("Original")
st.write(text)

case = case_folding(text)
st.subheader("Case Folding")
st.write(case)

clean = cleaning(case)
st.subheader("Cleaning")
st.write(clean)

stop = remove_stopword(clean)
st.subheader("Stopword Removal")
st.write(stop)

stem = stemming(stop)
st.subheader("Stemming")
st.write(stem)