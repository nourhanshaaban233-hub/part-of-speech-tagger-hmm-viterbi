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
%%{init: {'theme':'base','flowchart':{'curve':'basis','htmlLabels':true},'themeVariables':{'fontFamily':'Segoe UI, Inter, Helvetica, Arial, sans-serif','fontSize':'14px','primaryColor':'#D7F2EE','primaryBorderColor':'#0A7D70','primaryTextColor':'#053B35','secondaryColor':'#E4E1FA','secondaryBorderColor':'#5A48C2','secondaryTextColor':'#2A1F72','tertiaryColor':'#FDF1D2','tertiaryBorderColor':'#C98A0B','tertiaryTextColor':'#5C3E00','lineColor':'#7A8BA0','clusterBkg':'#F4F7FB','clusterBorder':'#B8C4D6','edgeLabelBackground':'#FFFFFF','actorBkg':'#D7F2EE','actorBorder':'#0A7D70','actorTextColor':'#053B35','signalColor':'#5A6B80','noteBkgColor':'#FDF1D2','noteBorderColor':'#C98A0B','labelBoxBkgColor':'#E4E1FA','cScale0':'#0A7D70','cScale1':'#5A48C2','cScale2':'#E07A5F','cScale3':'#2C62A0','cScale4':'#C98A0B','cScale5':'#C2477D','cScale6':'#4C8A2B','cScale7':'#0E9AA7','cScaleLabel0':'#ffffff','cScaleLabel1':'#ffffff','cScaleLabel2':'#ffffff','cScaleLabel3':'#ffffff','cScaleLabel4':'#ffffff','cScaleLabel5':'#ffffff','cScaleLabel6':'#ffffff','cScaleLabel7':'#ffffff'}}}%%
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
