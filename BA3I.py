
from collections import defaultdict


def eulerian_cycle(graph):
    remaining = {u: list(vs) for u, vs in graph.items()}

    start = next(iter(remaining))
    stack = [start]
    cycle = []

    while stack:
        u = stack[-1]

        if remaining.get(u):
            v = remaining[u].pop()
            stack.append(v)

        else:
            cycle.append(stack.pop())

    return cycle[::-1]


def genome_path_to_string(path):
    text = path[0]

    for node in path[1:]:
        text += node[-1]

    return text


def k_universal_circular_string(k):
    # Generate all binary k-mers
    kmers = [format(i, f"0{k}b") for i in range(2 ** k)]

    # Construct De Bruijn Graph
    graph = defaultdict(list)

    for kmer in kmers:
        graph[kmer[:-1]].append(kmer[1:])

    # Find Eulerian Cycle
    cycle = eulerian_cycle(graph)

    # Convert path into a string
    linear = genome_path_to_string(cycle)

    # Remove wrap-around characters
    return linear[:2 ** k]


def is_k_universal_circular(s, k):
    """Check whether every binary k-mer appears exactly once."""

    wrapped = s + s[:k - 1]

    found = [
        wrapped[i:i + k]
        for i in range(len(s))
    ]

    return len(found) == 2 ** k and len(set(found)) == 2 ** k


# ---- Terminal Input ----
print("Enter the value of k:")

k = int(input().strip())


# ---- Generate k-Universal Circular String ----
s = k_universal_circular_string(k)

# ---- Validate Result ----
valid = is_k_universal_circular(s, k)


# ---- Save Output to Text File ----
with open("k_universal_output.txt", "w") as file:

    file.write("k-Universal Circular String:\n")
    file.write(s + "\n\n")

    file.write(f"Length: {len(s)}\n")
    file.write(f"Valid: {valid}\n")


print("\nOutput successfully saved to k_universal_output.txt")
