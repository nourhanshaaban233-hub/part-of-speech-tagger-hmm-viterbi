# 🏷️ Part-of-Speech Tagging with a Hidden Markov Model

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/overview-dark.svg">
  <img src="assets/overview-light.svg" width="480" alt="In the test sentence “There were many pioneer PC contributors”, the first model wrongly calls “PC” and “contributors” verbs. With rules for new words, both are correctly labelled as nouns. 95.3% of 20,366 test words are correct. For new words, the share rises from 19% to 71%.">
</picture>
</p>

A computer has to know which words are nouns, verbs or adjectives before it can work with a sentence. This project teaches it that, with the probabilities computed by hand instead of using a ready-made tagger.

- **Problem:** The first model had no way to label a word it had never seen, so it called them all verbs. Only 19% of new words were right.
- **What we did:** Added a short set of spelling rules for new words: for example, a word ending in `-ing` is a verb, and a number is a number.
- **Result:** 71% of new words are now right, and total mistakes fell by 45%.

**[Open the notebook](notebooks/hmm_pos_tagging_viterbi.ipynb)** · **[See the test script](evaluate_full_test_set.py)** · [Run it yourself](#how-to-run)

*Python, NLTK, NumPy, pandas · Team project, Faculty of Computers and Data Science, Alexandria University (2023)*

---

## Results in detail

| Model | All test words<br>(20,366) | New words only<br>(1,457) |
|---|---|---|
| Probabilities only | 91.5% | 18.7% |
| **With rules for new words** | **95.3%** | **71.2%** |

The notebook tests a sample of 10 sentences (209 words) and gets 95.2% and 97.1%. The table above uses the same model on all 783 test sentences, so it is the fairer number. Run `evaluate_full_test_set.py` to get it again.

## How it works

```mermaid
%%{init: {'theme':'base','flowchart':{'curve':'basis','htmlLabels':true},'themeVariables':{'fontFamily':'Segoe UI, Inter, Helvetica, Arial, sans-serif','fontSize':'14px','primaryColor':'#D7F2EE','primaryBorderColor':'#0A7D70','primaryTextColor':'#053B35','secondaryColor':'#E4E1FA','secondaryBorderColor':'#5A48C2','secondaryTextColor':'#2A1F72','tertiaryColor':'#FDF1D2','tertiaryBorderColor':'#C98A0B','tertiaryTextColor':'#5C3E00','lineColor':'#7A8BA0','clusterBkg':'#F4F7FB','clusterBorder':'#B8C4D6','edgeLabelBackground':'#FFFFFF','actorBkg':'#D7F2EE','actorBorder':'#0A7D70','actorTextColor':'#053B35','signalColor':'#5A6B80','noteBkgColor':'#FDF1D2','noteBorderColor':'#C98A0B','labelBoxBkgColor':'#E4E1FA','cScale0':'#0A7D70','cScale1':'#5A48C2','cScale2':'#E07A5F','cScale3':'#2C62A0','cScale4':'#C98A0B','cScale5':'#C2477D','cScale6':'#4C8A2B','cScale7':'#0E9AA7','cScaleLabel0':'#ffffff','cScaleLabel1':'#ffffff','cScaleLabel2':'#ffffff','cScaleLabel3':'#ffffff','cScaleLabel4':'#ffffff','cScaleLabel5':'#ffffff','cScaleLabel6':'#ffffff','cScaleLabel7':'#ffffff'}}}%%
flowchart LR
    A[Penn Treebank sentences<br/>universal tagset, 12 tags] --> B[Train / test split<br/>80 / 20]
    B --> C[Emission matrix<br/>P word given tag]
    B --> D[Transition matrix<br/>P tag given previous tag]
    C --> E[Viterbi-style decoding<br/>best tag, word by word]
    D --> E
    E --> F{Unknown word?}
    F -->|No| G[HMM tag]
    F -->|Yes| H[Rule-based tagger<br/>regex patterns]
    H --> G
    G --> I[Tagged sentence]
    classDef c0 fill:#D7F2EE,stroke:#0A7D70,stroke-width:1.5px,color:#053B35
    class A,H c0
    classDef c1 fill:#E4E1FA,stroke:#5A48C2,stroke-width:1.5px,color:#2A1F72
    class B,I c1
    classDef c2 fill:#FCE3DA,stroke:#E07A5F,stroke-width:1.5px,color:#6B2A17
    class C c2
    classDef c3 fill:#DCEBFB,stroke:#2C62A0,stroke-width:1.5px,color:#12345C
    class D c3
    classDef c4 fill:#FDF1D2,stroke:#C98A0B,stroke-width:1.5px,color:#5C3E00
    class E c4
    classDef c5 fill:#FBE0EC,stroke:#C2477D,stroke-width:1.5px,color:#5E1638
    class F c5
    classDef c6 fill:#E2F4D8,stroke:#4C8A2B,stroke-width:1.5px,color:#24451A
    class G c6
```

1. **Data.** The NLTK Penn Treebank sample: 3,914 tagged sentences with 12 word types. 80% is for training and 20% for testing.
2. **Emission probabilities.** How likely each word is given a tag: `count(word, tag) / count(tag)`.
3. **Transition probabilities.** How likely a tag is given the previous tag, stored as a 12×12 matrix.
4. **Decoding.** For each word, pick the tag with the highest `transition × emission`.
5. **Rules for new words.** `-ing`, `-ed` and `-es` → verb, `'s` and plural `-s` → noun, numbers → number, trace symbols → X, and everything else → noun.

**A limit to know about.** The decoder keeps only the best tag at each step. This is a simplified form of the Viterbi algorithm, which compares complete paths through the sentence. Adding the full version is the next improvement.

The notebook also includes a small **story generator built on a Markov chain** of words.

## How to run

```bash
git clone https://github.com/nourhanshaaban233-hub/part-of-speech-tagger-hmm-viterbi.git
cd part-of-speech-tagger-hmm-viterbi
pip install -r requirements.txt
python evaluate_full_test_set.py
jupyter lab notebooks/hmm_pos_tagging_viterbi.ipynb
```

The script and the notebook download the `treebank` and `universal_tagset` data through NLTK on first run.

---

**Nourhan Aly El-Deweek** · [LinkedIn](https://www.linkedin.com/in/nourhan-aly-el-deweek-09853a221) · [More projects](https://github.com/nourhanshaaban233-hub)
