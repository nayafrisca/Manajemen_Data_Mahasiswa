import streamlit as st
import pandas as pd
import os
import hashlib

from utils.ner import extract_entity

st.set_page_config(
    page_title="Named Entity Recognition",
    page_icon="🏢",
    layout="wide"
)

st.title("🏢 Named Entity Recognition")

DATASET = "output/dataset_hasil.xlsx"

if not os.path.exists(DATASET):
    st.error("dataset_hasil.xlsx tidak ditemukan.")
    st.stop()

df = pd.read_excel(DATASET)

if "Isi" not in df.columns:
    st.error("Kolom 'Isi' tidak ditemukan.")
    st.stop()

# ==========================================
# Pastikan kolom tersedia
# ==========================================

if "Entity" not in df.columns:
    df["Entity"] = ""

if "Hash_Entity" not in df.columns:
    df["Hash_Entity"] = ""

# ==========================================
# Fungsi Hash
# ==========================================

def generate_hash(text):

    text = "" if pd.isna(text) else str(text)

    return hashlib.md5(
        text.encode("utf-8")
    ).hexdigest()

# ==========================================
# Analisis hanya artikel baru / berubah
# ==========================================

progress = st.progress(0)
status = st.empty()

total = len(df)
jumlah_dianalisis = 0

for i in range(total):

    text = str(df.at[i, "Isi"]) if pd.notna(df.at[i, "Isi"]) else ""

    current_hash = generate_hash(text)
    saved_hash = str(df.at[i, "Hash_Entity"])

    # Jika artikel tidak berubah dan Entity sudah ada
    if (
        current_hash == saved_hash
        and str(df.at[i, "Entity"]).strip() != ""
    ):
        progress.progress((i + 1) / total)
        continue

    entities = extract_entity(text)

    df.at[i, "Entity"] = ", ".join(entities)
    df.at[i, "Hash_Entity"] = current_hash

    jumlah_dianalisis += 1

    progress.progress((i + 1) / total)
    status.text(f"Menganalisis artikel {i + 1} dari {total}")

# ==========================================
# Simpan
# ==========================================

df.to_excel(DATASET, index=False)

progress.empty()
status.empty()

if jumlah_dianalisis == 0:
    st.success("✅ Semua artikel sudah dianalisis. Tidak ada data baru.")

else:
    st.success(f"✅ {jumlah_dianalisis} artikel berhasil dianalisis.")

# ==========================================
# Statistik Entity
# ==========================================

entity_list = []

for item in df["Entity"].fillna(""):

    for entity in str(item).split(","):

        entity = entity.strip()

        if entity != "":
            entity_list.append(entity)

st.divider()

st.subheader("📊 Ringkasan Entity")

if len(entity_list) > 0:

    entity_summary = (
        pd.Series(entity_list)
        .value_counts()
        .reset_index()
    )

    entity_summary.columns = [
        "Entity",
        "Jumlah"
    ]

    col1, col2 = st.columns([2, 3])

    with col1:
        st.dataframe(
            entity_summary,
            use_container_width=True,
            hide_index=True
        )

    with col2:
        st.bar_chart(
            entity_summary.set_index("Entity")
        )

else:
    st.info("Belum ada entity yang ditemukan.")

st.divider()

st.subheader("📄 Hasil Named Entity Recognition")

st.dataframe(
    df[
        [
            "Judul",
            "Entity"
        ]
    ],
    use_container_width=True,
    hide_index=True
)