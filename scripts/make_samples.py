"""Build small vocabulary samples in data/ from openly licensed lists."""
import io
import json
import zipfile
from urllib.request import Request, urlopen

import pandas as pd

PER_LEVEL = 20
GITHUB = "https://raw.githubusercontent.com"
HSK = GITHUB + "/marpalo/hsk-vocabulary-dataset/main/data/hsk30-words-{}.json"
KOREAN = GITHUB + "/iryna-dolid/tano-word-list/main/words.csv"
JLPT = ("https://www.kaggle.com/api/v1/datasets/download/"
        "robinpourtaud/jlpt-words-by-level")


def fetch(url):
    request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urlopen(request, timeout=60).read()


def save(df, level_col, name):
    df = df.dropna().drop_duplicates(df.columns[0])
    parts = [g.sample(min(PER_LEVEL, len(g)), random_state=42)
             for _, g in df.groupby(level_col)]
    sample = pd.concat(parts)
    sample.to_csv(f"data/{name}", index=False)
    print(f"{name}: {len(sample)} words, {len(parts)} levels")


def hsk():
    rows = []
    for level in ["1", "2", "3", "4", "5", "6", "7-9"]:
        for item in json.loads(fetch(HSK.format(level)))["items"]:
            for entry in item["full_definitions"][:1]:
                english = [m.split("; CL:")[0] for m in entry["meanings"]
                           if not m.startswith(("surname", "CL:"))]
                rows.append([item["word"], entry["pinyin"],
                             "; ".join(english[:2]) or None, f"HSK {level}"])
    columns = ["Simplified", "Pinyin", "English", "Level"]
    save(pd.DataFrame(rows, columns=columns), "Level", "hsk_sample.csv")


def korean():
    df = pd.read_csv(io.BytesIO(fetch(KOREAN)))
    df = df[df["type"] == "word"][["korean", "gloss_en", "level"]]
    df.columns = ["한글", "English", "LEVEL"]
    save(df, "LEVEL", "topik_sample.csv")


def jlpt():
    archive = zipfile.ZipFile(io.BytesIO(fetch(JLPT)))
    df = pd.read_csv(archive.open("jlpt_vocab.csv"))
    save(df, "JLPT Level", "jlpt_sample.csv")


for build in (hsk, korean, jlpt):
    try:
        build()
    except Exception as error:
        print(f"{build.__name__} FAILED: {error}")