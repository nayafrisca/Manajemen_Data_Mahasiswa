import re
import pandas as pd
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory

# Stopword
stop_factory = StopWordRemoverFactory()
stopword = stop_factory.create_stop_word_remover()

# Stemmer
stem_factory = StemmerFactory()
stemmer = stem_factory.create_stemmer()


def normalize_text(text):
    """
    Mengubah semua input menjadi string yang aman diproses.
    """

    if pd.isna(text):
        return ""

    return str(text)


def case_folding(text):

    text = normalize_text(text)

    return text.lower()


def cleaning(text):

    text = normalize_text(text)

    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^a-zA-Z\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def remove_stopword(text):

    text = normalize_text(text)

    return stopword.remove(text)


def stemming(text):

    text = normalize_text(text)

    return stemmer.stem(text)


def preprocess_text(text):

    text = case_folding(text)
    text = cleaning(text)
    text = remove_stopword(text)
    text = stemming(text)

    return text