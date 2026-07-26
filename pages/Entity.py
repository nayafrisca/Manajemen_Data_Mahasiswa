import streamlit as st
import pandas as pd
import os

from utils.ner import extract_entity

st.set_page_config(
    page_title="Named Entity Recognition",
    layout="wide"
)

st.title("🏢 Named Entity Recognition")

file_path = "output/dataset_hasil.xlsx"

if not os.path.exists(file_path):
    st.error("dataset_hasil.xlsx tidak ditemukan.")
    st.stop()

df = pd.read_excel(file_path)

if "Isi" not in df.columns:
    st.error("Kolom 'Isi' tidak ditemukan.")
    st.stop()

if st.button("Mulai NER"):

    progress = st.progress(0)

    entities = []

    total = len(df)

    for i, row in df.iterrows():

        entity = extract_entity(str(row["Isi"]))

        entities.append(", ".join(entity))

        progress.progress((i + 1) / total)

    df["Entity"] = entities

    df.to_excel(file_path, index=False)

    st.success("NER selesai.")

    st.dataframe(df)