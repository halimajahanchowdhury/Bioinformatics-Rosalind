
from collections import defaultdict, Counter


def eulerian_path(graph):
    out_deg = Counter()
    in_deg = Counter()

    for u, vs in graph.items():
        out_deg[u] += len(vs)

        for v in vs:
            in_deg[v] += 1

    nodes = set(out_deg) | set(in_deg)

    start = None

    for node in nodes:
        if out_deg[node] - in_deg[node] == 1:
            start = node
            break

    if start is None:
        start = next(iter(graph))

    remaining = {u: list(vs) for u, vs in graph.items()}

    stack = [start]
    path = []

    while stack:
        u = stack[-1]

        if remaining.get(u):
            v = remaining[u].pop()
            stack.append(v)
        else:
            path.append(stack.pop())

    return path[::-1]


def genome_path_to_string(path):
    text = path[0]

    for node in path[1:]:
        text += node[-1]

    return text


def string_reconstruction(patterns):
    graph = defaultdict(list)

    for kmer in patterns:
        graph[kmer[:-1]].append(kmer[1:])

    path = eulerian_path(graph)

    return genome_path_to_string(path)


def kmer_composition(text, k):
    return [
        text[i:i+k]
        for i in range(len(text) - k + 1)
    ]


# ---- Terminal Input ----
print("Enter k (length of each k-mer):")
k = int(input().strip())

print("\nEnter k-mers (one per line).")
print("Press Enter on an empty line to finish:\n")

patterns = []

while True:
    line = input().strip()

    if line == "":
        break

    patterns.append(line)


# ---- String Reconstruction ----
text = string_reconstruction(patterns)

# ---- Check Composition ----
matches = sorted(kmer_composition(text, k)) == sorted(patterns)


# ---- Save Output to Text File ----
with open("string_reconstruction_output.txt", "w") as file:

    file.write("Reconstructed String:\n")
    file.write(text + "\n\n")

    file.write(f"Composition matches: {matches}\n")


print("\nOutput successfully saved to string_reconstruction_output.txt")
