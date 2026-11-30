
import heapq

# Goal state
goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

# Heuristic 1: Misplaced Tiles
def misplaced_tiles(state):
    count = 0
    for i in range(9):
        if state[i] != 0 and state[i] != goal[i]:
            count += 1
    return count

# Heuristic 2: Manhattan Distance
def manhattan_distance(state):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            x, y = divmod(i, 3)
            gx, gy = divmod(state[i] - 1, 3)

            distance += abs(x - gx) + abs(y - gy)

    return distance

# Generate neighboring states
def get_neighbors(state):
    neighbors = []
    zero = state.index(0)

    moves = [-3, 3, -1, 1]

    for move in moves:
        new = zero + move

        if 0 <= new < 9:
            if move == -1 and zero % 3 == 0:
                continue

            if move == 1 and zero % 3 == 2:
                continue

            temp = list(state)
            temp[zero], temp[new] = temp[new], temp[zero]

            neighbors.append(tuple(temp))

    return neighbors

# A* Search Algorithm
def astar(start, heuristic):
    pq = [(heuristic(start), 0, start)]
    visited = set()
    nodes = 0

    while pq:
        f, g, state = heapq.heappop(pq)

        if state in visited:
            continue

        visited.add(state)
        nodes += 1

        if state == goal:
            return g, nodes

        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                new_g = g + 1

                heapq.heappush(
                    pq,
                    (new_g + heuristic(neighbor),
                     new_g, neighbor)
                )

    return -1, nodes

# Initial state
start = (1, 2, 3,
         4, 5, 6,
         0, 7, 8)

print("8 Puzzle Problem")
print("Initial State:", start)

# Compare both heuristics
heuristics = [
    ("Misplaced Tiles", misplaced_tiles),
    ("Manhattan Distance", manhattan_distance)
]

for name, heuristic in heuristics:
    cost, nodes = astar(start, heuristic)

    print("\nHeuristic:", name)
    print("Solution Cost:", cost)
    print("Nodes Explored:", nodes)
