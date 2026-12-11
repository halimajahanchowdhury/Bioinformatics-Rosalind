
from collections import defaultdict

def parse_adjacency_list(lines):
    graph = defaultdict(list)

    for line in lines:
        left, right = line.split("->")
        graph[left.strip()].extend(
            x.strip() for x in right.split(",")
        )

    return graph


def eulerian_cycle(graph, start=None):
    # Copy adjacency lists
    remaining = {u: list(vs) for u, vs in graph.items()}

    if start is None:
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


# ---- Terminal Input ----
print("Enter adjacency list (one edge list per line).")
print("Example: 0 -> 3")
print("Press Enter on an empty line to finish:\n")

lines = []

while True:
    line = input().strip()

    if line == "":
        break

    lines.append(line)


# ---- Build Graph ----
graph = parse_adjacency_list(lines)

# ---- Starting Node (Optional) ----
start = input("\nEnter starting node (or press Enter for default): ").strip()

if start == "":
    start = None


# ---- Find Eulerian Cycle ----
cycle = eulerian_cycle(graph, start)

total_edges = sum(len(v) for v in graph.values())
edges_used = len(cycle) - 1

# ---- Save Output to Text File ----
with open("eulerian_cycle_output.txt", "w") as file:

    file.write("Eulerian Cycle:\n")
    file.write("->".join(cycle) + "\n\n")

    file.write(f"Edges used: {edges_used}\n")
    file.write(f"Edges in graph: {total_edges}\n")

print("\nOutput successfully saved to eulerian_cycle_output.txt")
