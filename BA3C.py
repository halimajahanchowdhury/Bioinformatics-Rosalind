
from collections import defaultdict


def overlap_graph(patterns):
    # Map each (k-1)-prefix to the k-mers that start with it
    by_prefix = defaultdict(list)

    for p in patterns:
        by_prefix[p[:-1]].append(p)

    graph = {}

    for p in patterns:
        suffix = p[1:]  # Last k-1 characters of p
        neighbours = sorted(set(by_prefix.get(suffix, [])))

        if neighbours:
            graph.setdefault(p, [])

            for q in neighbours:
                if q not in graph[p]:
                    graph[p].append(q)

    return graph


# ---- Terminal input ----
print("Enter the k-mers (one per line).")
print("Press Enter on an empty line when finished:")

patterns = []

while True:
    pattern = input().strip()

    if pattern == "":
        break

    patterns.append(pattern)


# ---- Generate overlap graph ----
graph = overlap_graph(patterns)

for node in sorted(graph):
    for neighbour in graph[node]:
        print(f"{node} -> {neighbour}")
