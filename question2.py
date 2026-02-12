import string
from collections import Counter

FILENAME = "sample-file.txt"

def has_at_least_two_letters(token):
    # count letters in the token
    return sum(ch.isalpha() for ch in token) >= 2

with open(FILENAME, "r", encoding="utf-8") as f:
    # read the whole file
    text = f.read()

# split into tokens
raw_tokens = text.split()

cleaned_tokens = []
for tok in raw_tokens:
    # lowercase everything
    tok = tok.lower()

    # remove punctuation at the start and end
    tok = tok.strip(string.punctuation)

    # keep tokens with at least 2 letters
    if tok and has_at_least_two_letters(tok):
        cleaned_tokens.append(tok)

# build bigrams (pairs of consecutive words)
bigrams = []
for i in range(len(cleaned_tokens) - 1):
    bigram = cleaned_tokens[i] + " " + cleaned_tokens[i + 1]
    bigrams.append(bigram)

# count bigram frequencies
bigram_counts = Counter(bigrams)

# print the top 5 most common bigrams
for bg, count in bigram_counts.most_common(5):
    print(f"{bg} -> {count}")
