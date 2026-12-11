
from collections import defaultdict

def de_bruijn_from_kmers(patterns):
    graph = defaultdict(list)

    for kmer in patterns:
        graph[kmer[:-1]].append(kmer[1:])

    return {node: sorted(nbs) for node, nbs in sorted(graph.items())}


# ---- Terminal Input ----
print("Enter k-mers (one per line).")
print("Press Enter on an empty line to finish:\n")

patterns = []

while True:
    line = input().strip()

    if line == "":
        break

    patterns.append(line)


# ---- Generate De Bruijn Graph ----
graph = de_bruijn_from_kmers(patterns)

# ---- Save Output to Text File ----
with open("de_bruijn_output.txt", "w") as file:
    for node, neighbors in graph.items():
        file.write(f"{node} -> {','.join(neighbors)}\n")

print("\nOutput successfully saved to de_bruijn_output.txt")
