
from collections import defaultdict


def de_bruijn_from_string(text, k):
    graph = defaultdict(list)

    for i in range(len(text) - k + 1):
        kmer = text[i:i + k]

        # Edge: prefix -> suffix
        graph[kmer[:-1]].append(kmer[1:])

    # Sort neighbours while keeping repeated edges
    return {node: sorted(neighbours) for node, neighbours in graph.items()}


# ---- Terminal input ----
k = int(input("Enter k: "))
text = input("Enter DNA string: ").strip()


# ---- Generate De Bruijn graph ----
graph = de_bruijn_from_string(text, k)

for node in sorted(graph):
    print(f"{node} -> {', '.join(graph[node])}")


with open("BA3D_output.txt", "w") as file:
    for node in sorted(graph):
        file.write(f"{node} -> {', '.join(graph[node])}\n")

print("Output saved to BA3D_output.txt")