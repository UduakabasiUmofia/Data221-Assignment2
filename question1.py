import string
from collections import Counter

FILENAME = "sample-file.txt"

def has_at_least_two_letters(token):
    # count how many letters are in the word
    return sum(ch.isalpha() for ch in token) >= 2

with open(FILENAME, "r", encoding="utf-8") as f:
    # read the whole file
    text = f.read()

# split text into words
raw_tokens = text.split()

cleaned_tokens = []

for tok in raw_tokens:
    # make everything lowercase
    tok = tok.lower()

    # remove punctuation from the start and end
    tok = tok.strip(string.punctuation)

    # only keep words with at least 2 letters
    if tok and has_at_least_two_letters(tok):
        cleaned_tokens.append(tok)

# count how many times each word appears
counts = Counter(cleaned_tokens)

# print the top 10 most common words
for word, count in counts.most_common(10):
    print(f"{word} -> {count}")
