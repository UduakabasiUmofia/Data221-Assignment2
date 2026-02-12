import string

FILENAME = "sample-file.txt"

# store normalized lines as keys
# value = list of (line_number, original_line)
line_groups = {}

with open(FILENAME, "r", encoding="utf-8") as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    original_line = line.strip()  # keep original text

    # convert to lowercase
    cleaned = original_line.lower()

    # remove punctuation
    cleaned = cleaned.translate(str.maketrans('', '', string.punctuation))

    # remove all spaces
    cleaned = cleaned.replace(" ", "")

    # skip empty lines after cleaning
    if cleaned == "":
        continue

    # group by cleaned version
    if cleaned in line_groups:
        line_groups[cleaned].append((i + 1, original_line))
    else:
        line_groups[cleaned] = [(i + 1, original_line)]

# keep only groups with more than one line
duplicate_sets = [group for group in line_groups.values() if len(group) > 1]

# print number of sets
print("Number of near-duplicate sets:", len(duplicate_sets))

# print first 2 sets
for idx, group in enumerate(duplicate_sets[:2], start=1):
    print(f"\nSet {idx}:")
    for line_number, text in group:
        print(f"{line_number}: {text}")
