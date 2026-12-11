
def genome_path_to_string(path):
    """Reconstruct a string from consecutive, overlapping k-mers."""
    text = path[0]

    for kmer in path[1:]:
        text += kmer[-1]

    return text


# ---- Terminal input ----
print("Enter the k-mers (one per line).")
print("Press Enter on an empty line when finished:")

path = []

while True:
    kmer = input().strip()

    if kmer == "":
        break

    path.append(kmer)

print(genome_path_to_string(path))
