# 🌏Polyglot-Flow-Word-Processor
An AI-powered CJK writing environment that treats Chinese, Japanese, and Korean as a unified ecosystem. Using an XGBoost classifier (49.76% accuracy) and TF-IDF vectorization, it provides real-time proficiency gauging (HSK/JLPT/TOPIK) and cognate "Twin" suggestions. Features include stroke-complexity analysis and a universal linguistic bridge.

## 🚀 The Vision
Most language apps isolate CJK studies. **Polyglot Flow** bridges this gap by identifying **Kanji/Hanzi/Hanja cognates**, allowing users to leverage knowledge in one language to master others. It empowers learners to write naturally while receiving real-time proficiency insights.

## 🛠️ Technical Architecture
The project implements a complete Machine Learning Lifecycle:

* **Feature Engineering:** * **TF-IDF Vectorization:** Character-level n-grams to capture radical structures.
    * **Visual Complexity:** Custom features based on stroke counts and word length.
* **Model Performance:** Achieved a **49.76% accuracy breakthrough** using an **XGBoost Classifier**, specifically optimized to identify "Advanced" vs. "Beginner" vocabulary tiers.
* **Universal Bridge:** A cross-lingual search engine that connects 479 "Gold Words" existing across all three datasets.

## 📊 Core Features
* **Proficiency Heatmap:** Words are color-coded based on official proficiency levels (Green for Beginner, Red for Advanced).
* **Cognate "Twin" Detection:** Automatically displays equivalent words in the other two languages if a shared root exists.
* **Smart Upgrades:** Suggests higher-level synonyms based on input to ensure "Nuance Match."

## 🧪 Challenges & Evolution
* **Segmentation:** Transitioning from basic Regex to professional NLP engines (**Jieba**, **SudachiPy**) is the current roadmap priority.
* **Mapping:** Moving from English-based bridges to direct Hanja-to-Kanji character mapping to prevent semantic drift.

---
**Developer:** Linda Walton  
*Capstone Project: Exploring the intersection of Data Science and Comparative Linguistics.*
