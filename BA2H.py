def hamming_distance(a, b):
    """Number of positions where strings a and b differ."""
    return sum(1 for x, y in zip(a, b) if x != y)


def distance_between_pattern_and_strings(pattern, dna):
    k = len(pattern)
    total = 0

    for text in dna:
        # Find the smallest Hamming distance in this DNA string
        best = min(
            hamming_distance(pattern, text[i:i + k])
            for i in range(len(text) - k + 1)
        )

        total += best

    return total


# ---- User input ----
print("Enter Rosalind dataset:")

lines = []
while True:
    line = input().strip()
    if line == "":
        break
    lines.append(line)

pattern = lines[0]
dna = " ".join(lines[1:]).split()

print(distance_between_pattern_and_strings(pattern, dna))