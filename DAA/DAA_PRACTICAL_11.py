# All-Pairs Shortest Path using Floyd-Warshall Algorithm

import time

INF = float('inf')

# Weighted directed graph represented as an adjacency matrix
graph = [
    [0,   5,   INF, 10],
    [INF, 0,   3,   INF],
    [INF, INF, 0,   1],
    [INF, INF, INF, 0]
]


# Floyd-Warshall Algorithm
def floyd_warshall(graph):
    n = len(graph)
    dist = [row[:] for row in graph]

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


# Run Floyd-Warshall Algorithm
start = time.time()
shortest_paths = floyd_warshall(graph)
fw_time = time.time() - start

print("Shortest Distance Matrix:")
for row in shortest_paths:
    formatted_row = ["INF" if val == INF else str(val) for val in row]
    print(" ".join(f"{item:>4}" for item in formatted_row))

print("Floyd-Warshall Time:", fw_time)
print("Time Complexity: O(V^3)")

# Time Complexity: O(V^3)

# Output:
# Shortest Distance Matrix:
#    0    5    8    9
#  INF    0    3    4
#  INF  INF    0    1
#  INF  INF  INF    0
# Floyd-Warshall Time: 7.152557373046875e-06
# Time Complexity: O(V^3)
