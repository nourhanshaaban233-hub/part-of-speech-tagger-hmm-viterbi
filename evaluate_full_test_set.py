"""Score both taggers on the whole test set.

The notebook scores them on 10 random test sentences (209 words).
This script uses the same data split, probabilities and rules on all
783 test sentences (20,366 words).
"""
import re
from collections import Counter

import nltk
from sklearn.model_selection import train_test_split

# Same order as in the notebook. A word with no known tag falls on the first one.
TAGS = ["VERB", "ADJ", "ADP", "NOUN", "PRT", "ADV", "DET", "CONJ", ".", "NUM", "X", "PRON"]

RULES = [
    (r".*ing$", "VERB"),
    (r".*ed$", "VERB"),
    (r".*es$", "VERB"),
    (r".*\'s$", "NOUN"),
    (r".*s$", "NOUN"),
    (r"\*T?\*?-[0-9]+$", "X"),
    (r"^-?[0-9]+(.[0-9]+)?$", "NUM"),
    (r".*", "NOUN"),
]


def rule_tag(word):
    return next(tag for pattern, tag in RULES if re.match(pattern, word))


def train(words):
    tags = [tag for _, tag in words]
    return Counter(words), Counter(tags), Counter(zip(tags, tags[1:]))


def tag_words(words, model, use_rules):
    word_tag, tag_count, tag_pair = model
    result, previous = [], "."
    for word in words:
        scores = [
            word_tag[word, tag] / tag_count[tag] * tag_pair[previous, tag] / tag_count[previous]
            for tag in TAGS
        ]
        best = max(scores)
        if use_rules and (best == 0 or rule_tag(word) == "X"):
            previous = rule_tag(word)
        else:
            previous = TAGS[scores.index(best)]
        result.append(previous)
    return result


def percent(correct):
    return f"{100 * sum(correct) / len(correct):.1f}%"


def main():
    nltk.download("treebank", quiet=True)
    nltk.download("universal_tagset", quiet=True)
    sentences = list(nltk.corpus.treebank.tagged_sents(tagset="universal"))
    train_set, test_set = train_test_split(
        sentences, train_size=0.80, test_size=0.20, random_state=101
    )
    train_words = [pair for sentence in train_set for pair in sentence]
    test_words = [pair for sentence in test_set for pair in sentence]
    model = train(train_words)
    known = {word for word, _ in train_words}

    print(f"Test sentences: {len(test_set):,}   words: {len(test_words):,}")
    for name, use_rules in (("Probabilities only", False), ("With rules for new words", True)):
        predicted = tag_words([word for word, _ in test_words], model, use_rules)
        correct = [guess == tag for guess, (_, tag) in zip(predicted, test_words)]
        new = [ok for ok, (word, _) in zip(correct, test_words) if word not in known]
        print(f"{name}: all words {percent(correct)}, new words {percent(new)} of {len(new):,}")


if __name__ == "__main__":
    main()
