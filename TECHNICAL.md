# How the word-type tagger works

This guide shows how the program decides if a word is a noun, a verb or another type. There is no code here, only diagrams and tables.

[Back to the project](README.md)

---

## 1. Architecture

```mermaid
%%{init: {'theme':'base','flowchart':{'curve':'basis','htmlLabels':true},'themeVariables':{'fontSize':'14px','primaryColor':'#D7F2EE','primaryBorderColor':'#0A7D70','primaryTextColor':'#053B35','secondaryColor':'#E4E1FA','secondaryBorderColor':'#5A48C2','secondaryTextColor':'#2A1F72','tertiaryColor':'#FDF1D2','tertiaryBorderColor':'#C98A0B','tertiaryTextColor':'#5C3E00','lineColor':'#7A8BA0','clusterBkg':'#F4F7FB','clusterBorder':'#B8C4D6','edgeLabelBackground':'#FFFFFF','actorBkg':'#D7F2EE','actorBorder':'#0A7D70','actorTextColor':'#053B35','signalColor':'#5A6B80','noteBkgColor':'#FDF1D2','noteBorderColor':'#C98A0B','labelBoxBkgColor':'#E4E1FA','cScale0':'#0A7D70','cScale1':'#5A48C2','cScale2':'#E07A5F','cScale3':'#2C62A0','cScale4':'#C98A0B','cScale5':'#C2477D','cScale6':'#4C8A2B','cScale7':'#0E9AA7','cScaleLabel0':'#ffffff','cScaleLabel1':'#ffffff','cScaleLabel2':'#ffffff','cScaleLabel3':'#ffffff','cScaleLabel4':'#ffffff','cScaleLabel5':'#ffffff','cScaleLabel6':'#ffffff','cScaleLabel7':'#ffffff'}}}%%
flowchart LR
    S0["<b>Input</b><br/>3,914 sentences<br/>with word types"]
    S1["<b>Count</b><br/>Words for each type<br/>Types that follow"]
    S2["<b>Decide</b><br/>Best type for<br/>each word"]
    S3["<b>New word?</b><br/>8 spelling rules"]
    S4["<b>Output</b><br/>A type for<br/>every word"]
    S0 --> S1 --> S2 --> S3 --> S4
    classDef k0 fill:#D7F2EE,stroke:#0A7D70,stroke-width:1.5px,color:#053B35
    class S0 k0
    classDef k1 fill:#FDF1D2,stroke:#C98A0B,stroke-width:1.5px,color:#5C3E00
    class S3 k1
    classDef k2 fill:#E4E1FA,stroke:#5A48C2,stroke-width:1.5px,color:#2A1F72
    class S1 k2
    classDef k3 fill:#DCEBFB,stroke:#2C62A0,stroke-width:1.5px,color:#12345C
    class S2 k3
    classDef k4 fill:#E2F4D8,stroke:#4C8A2B,stroke-width:1.5px,color:#24451A
    class S4 k4
```

## 2. Learning steps

| Step | Input | What happens | Rule | Output |
|---|---|---|---|---|
| **1. Load** | Penn Treebank sample | Sentences where people already marked every word | 12 simple word types | Pairs of word and type |
| **2. Split** | Sentences | Divide at random, the same way every time | 80% to learn, 20% to test | Two sets |
| **3. Word chance** | Learning set | How often is this word this type? | Word with the type ÷ all words of the type | Emission chance |
| **4. Order chance** | Learning set | How often does this type follow the last one? | Pair of types ÷ all of the first type | Table of 12 × 12 |

## 3. How one word gets its type

```mermaid
%%{init: {'theme':'base','flowchart':{'curve':'basis','htmlLabels':true},'themeVariables':{'fontSize':'14px','primaryColor':'#D7F2EE','primaryBorderColor':'#0A7D70','primaryTextColor':'#053B35','secondaryColor':'#E4E1FA','secondaryBorderColor':'#5A48C2','secondaryTextColor':'#2A1F72','tertiaryColor':'#FDF1D2','tertiaryBorderColor':'#C98A0B','tertiaryTextColor':'#5C3E00','lineColor':'#7A8BA0','clusterBkg':'#F4F7FB','clusterBorder':'#B8C4D6','edgeLabelBackground':'#FFFFFF','actorBkg':'#D7F2EE','actorBorder':'#0A7D70','actorTextColor':'#053B35','signalColor':'#5A6B80','noteBkgColor':'#FDF1D2','noteBorderColor':'#C98A0B','labelBoxBkgColor':'#E4E1FA','cScale0':'#0A7D70','cScale1':'#5A48C2','cScale2':'#E07A5F','cScale3':'#2C62A0','cScale4':'#C98A0B','cScale5':'#C2477D','cScale6':'#4C8A2B','cScale7':'#0E9AA7','cScaleLabel0':'#ffffff','cScaleLabel1':'#ffffff','cScaleLabel2':'#ffffff','cScaleLabel3':'#ffffff','cScaleLabel4':'#ffffff','cScaleLabel5':'#ffffff','cScaleLabel6':'#ffffff','cScaleLabel7':'#ffffff'}}}%%
flowchart TB
    A["<b>Next word</b><br/>and the type before it"]
    B["<b>Score of all 12 types</b><br/>word chance × order chance"]
    C["<b>Is every score zero?</b><br/>The word is new"]
    R["<b>Use the spelling rules</b><br/>"]
    O["<b>Take the best type</b><br/>"]
    A --> B
    B --> C
    C -->|Yes| R
    C -->|No| O
    R --> O
    classDef k0 fill:#D7F2EE,stroke:#0A7D70,stroke-width:1.5px,color:#053B35
    class A k0
    classDef k1 fill:#FDF1D2,stroke:#C98A0B,stroke-width:1.5px,color:#5C3E00
    class R k1
    classDef k2 fill:#E4E1FA,stroke:#5A48C2,stroke-width:1.5px,color:#2A1F72
    class B k2
    classDef k3 fill:#DCEBFB,stroke:#2C62A0,stroke-width:1.5px,color:#12345C
    class C k3
    classDef k4 fill:#E2F4D8,stroke:#4C8A2B,stroke-width:1.5px,color:#24451A
    class O k4
```

If the spelling rules say *X* (a trace sign), that answer is used also for known words.

## 4. The spelling rules

| The word | Type |
|---|---|
| ends in -ing, -ed or -es | Verb |
| ends in 's or -s | Noun |
| is a trace sign such as `*T*-1` | X |
| is a number | Number |
| is anything else | Noun |

## 5. The story generator

```mermaid
%%{init: {'theme':'base','flowchart':{'curve':'basis','htmlLabels':true},'themeVariables':{'fontSize':'14px','primaryColor':'#D7F2EE','primaryBorderColor':'#0A7D70','primaryTextColor':'#053B35','secondaryColor':'#E4E1FA','secondaryBorderColor':'#5A48C2','secondaryTextColor':'#2A1F72','tertiaryColor':'#FDF1D2','tertiaryBorderColor':'#C98A0B','tertiaryTextColor':'#5C3E00','lineColor':'#7A8BA0','clusterBkg':'#F4F7FB','clusterBorder':'#B8C4D6','edgeLabelBackground':'#FFFFFF','actorBkg':'#D7F2EE','actorBorder':'#0A7D70','actorTextColor':'#053B35','signalColor':'#5A6B80','noteBkgColor':'#FDF1D2','noteBorderColor':'#C98A0B','labelBoxBkgColor':'#E4E1FA','cScale0':'#0A7D70','cScale1':'#5A48C2','cScale2':'#E07A5F','cScale3':'#2C62A0','cScale4':'#C98A0B','cScale5':'#C2477D','cScale6':'#4C8A2B','cScale7':'#0E9AA7','cScaleLabel0':'#ffffff','cScaleLabel1':'#ffffff','cScaleLabel2':'#ffffff','cScaleLabel3':'#ffffff','cScaleLabel4':'#ffffff','cScaleLabel5':'#ffffff','cScaleLabel6':'#ffffff','cScaleLabel7':'#ffffff'}}}%%
flowchart LR
    S0["<b>Stories</b><br/>Clean text"]
    S1["<b>Pairs of words</b><br/>What follows<br/>each pair?"]
    S2["<b>Choose</b><br/>By chance, common<br/>ones more often"]
    S3["<b>New text</b><br/>Two words<br/>at a time"]
    S0 --> S1 --> S2 --> S3
    classDef k0 fill:#D7F2EE,stroke:#0A7D70,stroke-width:1.5px,color:#053B35
    class S0 k0
    classDef k2 fill:#E4E1FA,stroke:#5A48C2,stroke-width:1.5px,color:#2A1F72
    class S1 k2
    classDef k3 fill:#DCEBFB,stroke:#2C62A0,stroke-width:1.5px,color:#12345C
    class S2 k3
    classDef k4 fill:#E2F4D8,stroke:#4C8A2B,stroke-width:1.5px,color:#24451A
    class S3 k4
```

## 6. Libraries and functions

| Library | Functions | Used here for |
|---|---|---|
| NLTK | `treebank.tagged_sents` `word_tokenize` `RegexpTagger` | Data, words and spelling rules |
| scikit-learn | `train_test_split` | Divide the sentences |
| NumPy, pandas | `zeros` `DataFrame` | Table of 12 × 12 |
| Python | `re` `random.choices` | Clean text, choose the next words |

## 7. Results and limits

| Test | Before the rules | With the rules |
|---|---|---|
| All 20,366 test words | 91.5% | **95.3%** |
| 1,457 new words | 18.7% | **71.2%** |

- The program keeps only the best type at each step. The full Viterbi method compares whole paths. That is the next improvement.
- Names are marked as nouns only by the last rule.
- The rules are for English.

---

[Back to the project](README.md)
