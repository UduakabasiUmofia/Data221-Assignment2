# I created a function that finds lines containing a keyword (case-insensitive)

def find_lines_containing(filename, keyword):
    results = []

    # I opened the file and read all lines
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # I looped through lines and checked if keyword appears (case-insensitive)
    for index, line in enumerate(lines):
        if keyword.lower() in line.lower():
            results.append((index + 1, line.strip()))

    return results


# I tested the function using sample-file.txt with keyword "lorem"
matches = find_lines_containing("sample-file.txt", "lorem")

# I printed how many matching lines were found
print("Number of matching lines:", len(matches))

# I printed the first 3 matching lines
print("\nFirst 3 matching lines:")
for line_number, text in matches[:3]:
    print(f"{line_number}: {text}")
