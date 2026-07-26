import streamlit as st
import pandas as pd
import plotly.express as px
import os
from datetime import datetime

# =====================================================
# KONFIGURASI
# =====================================================

st.set_page_config(
    page_title="Dashboard",
    page_icon="🌊",
    layout="wide"
)

st.title("🌊 Dashboard Media Monitoring Giant Sea Wall")

DATASET = "output/dataset_hasil.xlsx"
TFIDF = "output/hasil_tfidf.xlsx"
WORDCLOUD = "output/wordcloud.png"

# =====================================================
# CEK DATASET
# =====================================================

if not os.path.exists(DATASET):
    st.warning("Dataset belum tersedia.")
    st.stop()

df = pd.read_excel(DATASET)

# =====================================================
# LAST UPDATE
# =====================================================

last_update = datetime.fromtimestamp(
    os.path.getmtime(DATASET)
)

st.caption(
    f"🕒 Dataset terakhir diperbarui : {last_update.strftime('%d-%m-%Y %H:%M:%S')}"
)

# =====================================================
# SIDEBAR FILTER
# =====================================================

st.sidebar.header("🔍 Filter Dashboard")

filtered_df = df.copy()

# ------------------------------
# Cari Judul
# ------------------------------

keyword = st.sidebar.text_input(
    "Cari Judul Artikel"
)

if keyword:

    filtered_df = filtered_df[
        filtered_df["Judul"]
        .astype(str)
        .str.contains(
            keyword,
            case=False,
            na=False
        )
    ]

# ------------------------------
# Filter Sentimen
# ------------------------------

if "Sentimen" in filtered_df.columns:

    sentiment_option = sorted(
        filtered_df["Sentimen"]
        .dropna()
        .astype(str)
        .unique()
    )

    selected_sentiment = st.sidebar.multiselect(
        "Sentimen",
        options=sentiment_option,
        default=sentiment_option
    )

    filtered_df = filtered_df[
        filtered_df["Sentimen"]
        .isin(selected_sentiment)
    ]

# ------------------------------
# Filter Status
# ------------------------------

if "Status" in filtered_df.columns:

    status_option = sorted(
        filtered_df["Status"]
        .dropna()
        .astype(str)
        .unique()
    )

    selected_status = st.sidebar.multiselect(
        "Status Scraping",
        options=status_option,
        default=status_option
    )

    filtered_df = filtered_df[
        filtered_df["Status"]
        .isin(selected_status)
    ]

# ------------------------------
# Filter Entity
# ------------------------------

if "Entity" in filtered_df.columns:

    entity_set = set()

    for item in filtered_df["Entity"].fillna(""):

        for entity in str(item).split(","):

            entity = entity.strip()

            if entity != "":
                entity_set.add(entity)

    entity_option = sorted(list(entity_set))

    selected_entity = st.sidebar.multiselect(
        "Entity",
        options=entity_option
    )

    if selected_entity:

        filtered_df = filtered_df[
            filtered_df["Entity"].apply(
                lambda x: any(
                    ent in str(x)
                    for ent in selected_entity
                )
            )
        ]

# ------------------------------
# Jumlah Preview
# ------------------------------

preview_rows = st.sidebar.slider(
    "Jumlah Data Preview",
    min_value=5,
    max_value=100,
    value=20,
    step=5
)

# =====================================================
# KPI
# =====================================================

total = len(filtered_df)

if "Status" in filtered_df.columns:

    berhasil = (
        filtered_df["Status"]
        .astype(str)
        .str.lower()
        .eq("berhasil")
        .sum()
    )

    gagal = (
        filtered_df["Status"]
        .astype(str)
        .str.lower()
        .eq("gagal")
        .sum()
    )

else:

    berhasil = 0
    gagal = 0

if "Sentimen" in filtered_df.columns:

    sentiment_series = (
        filtered_df["Sentimen"]
        .fillna("")
        .astype(str)
        .str.lower()
    )

    positive = (sentiment_series == "positive").sum()
    neutral = (sentiment_series == "neutral").sum()
    negative = (sentiment_series == "negative").sum()

else:

    positive = 0
    neutral = 0
    negative = 0

c1, c2, c3, c4, c5, c6 = st.columns(6)

c1.metric(
    "📰 Artikel",
    total
)

c2.metric(
    "✅ Berhasil",
    berhasil
)

c3.metric(
    "❌ Gagal",
    gagal
)

c4.metric(
    "😊 Positive",
    positive
)

c5.metric(
    "😐 Neutral",
    neutral
)

c6.metric(
    "☹ Negative",
    negative
)

st.divider()

# =====================================================
# BARIS PERTAMA
# =====================================================

left, right = st.columns(2)

# =====================================================
# PIE CHART
# =====================================================

with left:

    st.subheader("📈 Distribusi Sentimen")

    if "Sentimen" in filtered_df.columns:

        sentiment_df = (
            filtered_df["Sentimen"]
            .astype(str)
            .str.capitalize()
            .value_counts()
            .reset_index()
        )

        sentiment_df.columns = [
            "Sentimen",
            "Jumlah"
        ]

        fig = px.pie(
            sentiment_df,
            names="Sentimen",
            values="Jumlah",
            hole=0.45
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info(
            "Belum ada hasil analisis sentimen."
        )

# =====================================================
# TF-IDF
# =====================================================

with right:

    st.subheader("🔑 Top Keyword")

    if os.path.exists(TFIDF):

        keyword_df = pd.read_excel(TFIDF)

        if "Hash_TFIDF" in keyword_df.columns:

            keyword_df = keyword_df.drop(
                columns=["Hash_TFIDF"]
            )

        fig = px.bar(
            keyword_df,
            x="Keyword",
            y="Score",
            text_auto=".3f"
        )

        fig.update_layout(
            xaxis_title="Keyword",
            yaxis_title="TF-IDF Score"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info(
            "Silakan jalankan halaman TF-IDF terlebih dahulu."
        )

st.divider()
# =====================================================
# BARIS KEDUA
# =====================================================

left, right = st.columns(2)

# =====================================================
# TOP ENTITY
# =====================================================

with left:

    st.subheader("🏢 Top Named Entity")

    if "Entity" in filtered_df.columns:

        entity_list = []

        for item in filtered_df["Entity"].fillna(""):

            entities = [
                e.strip()
                for e in str(item).split(",")
                if e.strip() != ""
            ]

            entity_list.extend(entities)

        if len(entity_list) > 0:

            entity_df = (
                pd.Series(entity_list)
                .value_counts()
                .reset_index()
            )

            entity_df.columns = [
                "Entity",
                "Jumlah"
            ]

            fig = px.bar(
                entity_df,
                x="Entity",
                y="Jumlah",
                text="Jumlah"
            )

            fig.update_layout(
                xaxis_title="Entity",
                yaxis_title="Frekuensi"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.info("Belum ada entity yang ditemukan.")

    else:

        st.info("NER belum dijalankan.")

# =====================================================
# WORD CLOUD
# =====================================================

with right:

    st.subheader("☁ Word Cloud")

    if os.path.exists(WORDCLOUD):

        st.image(
            WORDCLOUD,
            use_container_width=True
        )

    else:

        st.info(
            "Silakan generate Word Cloud terlebih dahulu."
        )

st.divider()

# =====================================================
# RINGKASAN DATA
# =====================================================

st.subheader("📊 Ringkasan Dataset")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Jumlah Artikel",
        total
    )

with col2:

    if total > 0:

        success_rate = round(
            berhasil / total * 100,
            2
        )

    else:

        success_rate = 0

    st.metric(
        "Persentase Scraping Berhasil",
        f"{success_rate}%"
    )

with col3:

    if total > 0:

        sentiment_rate = round(
            (
                positive +
                neutral +
                negative
            ) / total * 100,
            2
        )

    else:

        sentiment_rate = 0

    st.metric(
        "Artikel Memiliki Sentimen",
        f"{sentiment_rate}%"
    )

st.divider()

# =====================================================
# DISTRIBUSI STATUS
# =====================================================

if "Status" in filtered_df.columns:

    st.subheader("📂 Distribusi Status Scraping")

    status_df = (
        filtered_df["Status"]
        .value_counts()
        .reset_index()
    )

    status_df.columns = [
        "Status",
        "Jumlah"
    ]

    fig = px.bar(
        status_df,
        x="Status",
        y="Jumlah",
        text="Jumlah"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

# =====================================================
# PREVIEW DATASET
# =====================================================

st.subheader("📄 Preview Dataset")

show_columns = []

candidate_columns = [
    "Judul",
    "Status",
    "Sentimen",
    "Confidence",
    "Entity"
]

for col in candidate_columns:

    if col in filtered_df.columns:
        show_columns.append(col)

if len(show_columns) > 0:

    st.dataframe(
        filtered_df[
            show_columns
        ].head(preview_rows),
        use_container_width=True,
        hide_index=True
    )

else:

    st.dataframe(
        filtered_df.head(preview_rows),
        use_container_width=True,
        hide_index=True
    )

st.caption(
    f"Menampilkan {min(preview_rows, len(filtered_df))} dari {len(filtered_df)} artikel."
)

st.divider()

# =====================================================
# DOWNLOAD DATASET
# =====================================================

csv = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇️ Download Dataset (CSV)",
    data=csv,
    file_name="dataset_hasil.csv",
    mime="text/csv"
)

st.divider()

# =====================================================
# INFORMASI DASHBOARD
# =====================================================

st.info(
    """
Dashboard ini menampilkan hasil analisis media monitoring Giant Sea Wall.

Visualisasi meliputi:
- Distribusi Sentimen
- Top Keyword (TF-IDF)
- Top Named Entity
- Word Cloud
- Statistik Dataset

Seluruh visualisasi mengikuti filter yang dipilih pada sidebar.
"""
)