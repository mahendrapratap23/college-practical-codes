# Travelling Salesman Problem (TSP) using Dynamic Programming (Held-Karp)

import time

# Distance matrix representing costs between cities (0, 1, 2, 3)
graph = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]


# Travelling Salesman Problem using bitmask DP
def tsp(graph):
    n = len(graph)
    all_visited = (1 << n) - 1
    memo = {}
    parent = {}

    def solve(mask, pos):
        if mask == all_visited:
            return graph[pos][0]

        state = (mask, pos)
        if state in memo:
            return memo[state]

        min_cost = float('inf')
        best_next = None

        for city in range(n):
            if (mask & (1 << city)) == 0:
                cost = graph[pos][city] + solve(mask | (1 << city), city)
                if cost < min_cost:
                    min_cost = cost
                    best_next = city

        memo[state] = min_cost
        parent[state] = best_next
        return min_cost

    min_cost = solve(1, 0)

    # Reconstruct optimal tour
    tour = [0]
    mask = 1
    pos = 0
    while mask != all_visited:
        next_city = parent[(mask, pos)]
        tour.append(next_city)
        mask |= (1 << next_city)
        pos = next_city
    tour.append(0)

    return min_cost, tour


# Run TSP
start = time.time()
min_cost, tour = tsp(graph)
tsp_time = time.time() - start

print("Optimal Tour:", " -> ".join(map(str, tour)))
print("Minimum Cost:", min_cost)
print("TSP Time:", tsp_time)
print("Time Complexity: O(n^2 * 2^n)")

# Time Complexity: O(n^2 * 2^n)

# Output:
# Optimal Tour: 0 -> 1 -> 3 -> 2 -> 0
# Minimum Cost: 80
# TSP Time: 1.0013580322265625e-05
# Time Complexity: O(n^2 * 2^n)
