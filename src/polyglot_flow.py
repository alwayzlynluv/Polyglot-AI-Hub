"""Polyglot Flow: load the vocabulary lists and predict a word's level."""
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

# The data/ folder sits next to src/, so this works from any computer
DATA = Path(__file__).resolve().parent.parent / "data"


def load_hsk():
    """Chinese words, with their HSK level."""
    return pd.read_csv(DATA / "hsk_sample.csv").rename(columns={"Pinyin": "PINYIN"})


def load_jlpt():
    """Japanese words, with their JLPT level."""
    return pd.read_csv(DATA / "jlpt_sample.csv")


def load_topik():
    """Korean words, with their level."""
    return pd.read_csv(DATA / "topik_sample.csv")


def load_all():
    """All three languages in one table: Word, English, Target, Lang."""
    parts = [
        (load_hsk(), "Simplified", "Level", "CH"),
        (load_jlpt(), "Original", "JLPT Level", "JP"),
        (load_topik(), "한글", "LEVEL", "KR"),
    ]
    tables = []
    for df, word, level, lang in parts:
        table = df[[word, "English", level]].copy()
        table.columns = ["Word", "English", "Target"]
        table["Lang"] = lang
        tables.append(table)
    words = pd.concat(tables, ignore_index=True).dropna()
    words["Target"] = words["Target"].astype(str).str.extract(r"(\d+)", expand=False)
    return words


def train(words):
    """Teach a model to guess the level from the word and its language."""
    features = ColumnTransformer([
        ("word", TfidfVectorizer(analyzer="char", ngram_range=(1, 2)), "Word"),
        ("lang", OneHotEncoder(), ["Lang"]),
    ])
    model = Pipeline([
        ("features", features),
        ("classifier", RandomForestClassifier(n_estimators=100, random_state=42)),
    ])
    return model.fit(words[["Word", "Lang"]], words["Target"])


def predict_level(model, word, lang):
    """Guess the level of one word. lang is CH, JP or KR."""
    return model.predict(pd.DataFrame({"Word": [word], "Lang": [lang]}))[0]