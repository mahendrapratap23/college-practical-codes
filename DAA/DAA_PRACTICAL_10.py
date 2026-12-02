# Minimum Spanning Tree (MST) using Kruskal's Algorithm

import time

# Weighted graph represented as a list of edges: (weight, u, v)
num_vertices = 5
edges = [
    (2, 0, 1),
    (3, 0, 2),
    (1, 1, 2),
    (4, 1, 3),
    (5, 2, 4),
    (6, 3, 4)
]


# Disjoint Set Union (Union-Find) helper functions
def find(parent, node):
    if parent[node] != node:
        parent[node] = find(parent, parent[node])
    return parent[node]


def union(parent, rank, u, v):
    root_u = find(parent, u)
    root_v = find(parent, v)

    if root_u != root_v:
        if rank[root_u] < rank[root_v]:
            parent[root_u] = root_v
        elif rank[root_u] > rank[root_v]:
            parent[root_v] = root_u
        else:
            parent[root_v] = root_u
            rank[root_u] += 1
        return True
    return False


# Kruskal's Algorithm
def kruskal(num_vertices, edges):
    sorted_edges = sorted(edges)
    parent = [i for i in range(num_vertices)]
    rank = [0] * num_vertices

    mst_edges = []
    total_cost = 0

    for weight, u, v in sorted_edges:
        if union(parent, rank, u, v):
            mst_edges.append((u, v, weight))
            total_cost += weight
            if len(mst_edges) == num_vertices - 1:
                break

    return mst_edges, total_cost


# Run Kruskal's Algorithm
start = time.time()
mst_edges, total_cost = kruskal(num_vertices, edges)
kruskal_time = time.time() - start

print("Edges in MST:")
for u, v, weight in mst_edges:
    print(f"{u} - {v} with weight {weight}")

print("Total Cost of MST:", total_cost)
print("Kruskal's Time:", kruskal_time)
print("Time Complexity: O(E log E)")

# Time Complexity: O(E log E)

# Output:
# Edges in MST:
# 1 - 2 with weight 1
# 0 - 1 with weight 2
# 1 - 3 with weight 4
# 2 - 4 with weight 5
# Total Cost of MST: 12
# Kruskal's Time: 5.0067901611328125e-06
# Time Complexity: O(E log E)
