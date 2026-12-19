# 🏷️ Part-of-Speech Tagging with a Hidden Markov Model

A part-of-speech tagger **built from scratch**: emission and transition probabilities computed by hand, decoded with the **Viterbi algorithm**, then improved with a **rule-based fallback** for words the model has never seen.

![Python](https://img.shields.io/badge/Python-3.8-3776AB?logo=python&logoColor=white)
![NLTK](https://img.shields.io/badge/NLTK-Penn%20Treebank-154F5B)
![Algorithm](https://img.shields.io/badge/Algorithm-HMM%20%2B%20Viterbi-5A48C2)
![Accuracy](https://img.shields.io/badge/Accuracy-97.1%25-success)

*Team project, Faculty of Computers and Data Science, Alexandria University (2023).*

---

## Results

| Model | Accuracy on the test sentences |
|---|---|
| HMM + Viterbi | 95.2% |
| **HMM + Viterbi + rule-based tagger for unknown words** | **97.1%** |

## How it works

```mermaid
flowchart LR
    A[Penn Treebank sentences<br/>universal tagset, 12 tags] --> B[Train / test split<br/>80 / 20]
    B --> C[Emission matrix<br/>P word given tag]
    B --> D[Transition matrix<br/>P tag given previous tag]
    C --> E[Viterbi decoding<br/>most likely tag sequence]
    D --> E
    E --> F{Unknown word?}
    F -->|No| G[HMM tag]
    F -->|Yes| H[Rule-based tagger<br/>regex patterns]
    H --> G
    G --> I[Tagged sentence]
```

1. **Data.** The NLTK Penn Treebank sample (about 3,900 tagged sentences), mapped to the 12-tag universal tagset.
2. **Emission probabilities.** How likely each word is given a tag: `count(word, tag) / count(tag)`.
3. **Transition probabilities.** How likely a tag is given the previous tag, stored as a 12×12 matrix.
4. **Viterbi.** For each word, pick the tag that maximises `transition × emission`, step by step through the sentence.
5. **The weakness.** Words never seen in training have zero emission probability, so the model guesses. Names and rare words are often wrong.
6. **The fix.** A regex tagger for unseen words: `-ing` / `-ed` / `-es` → VERB, `'s` and plural `-s` → NOUN, numbers → NUM, trace symbols → X, and NOUN as the default. That raised accuracy from **95.2% to 97.1%**.

The notebook also includes a small **story generator built on a Markov chain** of words.

## How to run

```bash
git clone https://github.com/nourhanshaaban233-hub/part-of-speech-tagger-hmm-viterbi.git
cd part-of-speech-tagger-hmm-viterbi
pip install -r requirements.txt
jupyter lab notebooks/hmm_pos_tagging_viterbi.ipynb
```

The notebook downloads the `treebank` and `universal_tagset` corpora through NLTK on first run.

---

**Nourhan Aly El-Deweek** · [LinkedIn](https://www.linkedin.com/in/nourhan-aly-el-deweek-09853a221)
