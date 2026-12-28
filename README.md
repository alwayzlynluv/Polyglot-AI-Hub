# Polyglot AI Hub 🌐🤖

NLP tools for language learners, starting with Chinese, Japanese and Korean. The first project, **Polyglot Flow**, estimates the proficiency level of a piece of writing and suggests related words ("twins") across the three languages.

> **Status:** in progress. Next up: automated tests on every change and a live demo page (see the Roadmap below).

---

## 📂 Projects

| Project | What it does | Status |
| :--- | :--- | :--- |
| [Polyglot Flow](./NLP-Projects/Polyglot-Flow-Word-Processor.ipynb) | Scores CJK text by proficiency level (TF-IDF + XGBoost) and suggests cross-language "twin" words. [Full write-up](./NLP-Projects/README.md) | In progress |
| HSK Level Classifier | Predicts the HSK difficulty level of Chinese text | Planned |
| Kanji-to-Speech | Recognizes Japanese characters and reads them aloud | Planned |

## 🧭 How Polyglot Flow works

- **Universal Bridge:** treats Chinese, Japanese and Korean as one connected dataset by linking shared roots: Hanzi (Chinese), Kanji (Japanese) and Hanja (Korean).
- **Level Gauge:** estimates the proficiency level of any sentence, scaling from single anchor words to whole-dictionary analysis.
- **Global Intelligence Report:** a "Generate Report" view that shows how a text draws on each of the three languages.

Pipeline: load leveled vocabulary lists → vectorize text with TF-IDF → classify the level with XGBoost → suggest related words across languages.

**Current results:** an early baseline of about 50% accuracy (49.76%) at predicting a word's level. Improving it is a main goal of the roadmap.

## 🌍 Languages and levels

The goal is to cover every level of each language, from beginner to advanced.

| Language | Level scale | Status |
| :--- | :--- | :--- |
| Mandarin Chinese | HSK 1–6 | In progress |
| Japanese | JLPT N5–N1 | In progress |
| Korean | TOPIK 1–6 | In progress |
| Cantonese | To be defined | Planned |
| Swahili | To be defined | Planned |
| Lingala | To be defined | Planned |
| Mankon (Cameroon) | To be defined | Planned |
| European languages (French first) | CEFR A1–C2 | Planned |

## ▶️ Run it

Open the notebook in Google Colab with the badge at the top of [the notebook](./NLP-Projects/Polyglot-Flow-Word-Processor.ipynb). You can also open this repo in GitHub Codespaces (Code → Codespaces) to run it in the browser.

The notebook reads small sample word lists from `data/`, so it runs without uploading files. To install the packages, run `pip install -r requirements.txt`.

## 🛠️ Tech stack

Python · pandas · NumPy · scikit-learn · XGBoost · matplotlib · seaborn · Jupyter / Google Colab

## 🗺️ Roadmap

**Make it production-ready**
- [x] Sample data in the repo and a `requirements.txt`
- [x] Core code moved out of the notebook into a Python module
- [ ] Automated data and model tests on every pull request (GitHub Actions CI)
- [ ] Live demo page on GitHub Pages, rebuilt automatically on every push (CD)
- [ ] Release v1.0

**Make it smarter**
- [ ] Raise level-prediction accuracy above the 49.76% baseline
- [ ] Cross-lingual embeddings for better matches between languages
- [ ] Better handling of meaning drift in advanced writing

**Add languages**
- [ ] Cantonese
- [ ] Swahili, Lingala and Mankon
- [ ] European languages, starting with French

## 💡 Potential projects

- **Cross-Language Voice Command Parser:** turns spoken commands in English or Japanese into ROS 2 movement actions for a robot.
- **Technical Terminology Extractor:** scans Japanese robotics research papers and builds a database of key AI terms.
- **Speech-to-action on edge devices:** runs the language models on small physical devices for real-time voice control.

## 👤 Author

Linda Walton · [GitHub](https://github.com/alwayzlynluv) · [LinkedIn](https://www.linkedin.com/in/linda-walton-30997774/)
