
from collections import defaultdict, Counter


def parse_adjacency_list(lines):
    graph = defaultdict(list)

    for line in lines:
        left, right = line.split("->")
        graph[left.strip()].extend(
            x.strip() for x in right.split(",")
        )

    return graph


def find_path_endpoints(graph):
    """Find the starting and ending nodes using degree imbalance."""

    out_deg = Counter()
    in_deg = Counter()

    for u, vs in graph.items():
        out_deg[u] += len(vs)

        for v in vs:
            in_deg[v] += 1

    nodes = set(out_deg) | set(in_deg)

    start = end = None

    for node in nodes:
        if out_deg[node] - in_deg[node] == 1:
            start = node

        elif in_deg[node] - out_deg[node] == 1:
            end = node

    if start is None:
        start = next(iter(graph))

    return start, end


def eulerian_path(graph):
    start, _ = find_path_endpoints(graph)

    # Copy adjacency lists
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


# ---- Terminal Input ----
print("Enter adjacency list (one line at a time).")
print("Example: 0 -> 2")
print("Press Enter on an empty line to finish:\n")

lines = []

while True:
    line = input().strip()

    if line == "":
        break

    lines.append(line)


# ---- Build Graph ----
graph = parse_adjacency_list(lines)


# ---- Find Eulerian Path ----
path = eulerian_path(graph)

total_edges = sum(len(v) for v in graph.values())
edges_used = len(path) - 1


# ---- Save Output to Text File ----
with open("eulerian_path_output.txt", "w") as file:

    file.write("Eulerian Path:\n")
    file.write("->".join(path) + "\n\n")

    file.write(f"Edges used: {edges_used}\n")
    file.write(f"Edges in graph: {total_edges}\n")


print("\nOutput successfully saved to eulerian_path_output.txt")
