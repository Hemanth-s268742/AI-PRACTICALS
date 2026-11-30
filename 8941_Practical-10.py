
# Practical 10: Value Iteration in Grid World
# Reinforcement Learning

# Grid World
ROWS = 4
COLS = 4

# Rewards
GOAL = (3, 3)
OBSTACLE = (1, 1)

GAMMA = 0.9
THETA = 0.001

ACTIONS = {
    "UP": (-1, 0),
    "DOWN": (1, 0),
    "LEFT": (0, -1),
    "RIGHT": (0, 1)
}

# Initialize values
V = {}

for r in range(ROWS):
    for c in range(COLS):
        V[(r, c)] = 0.0

# Check valid movement
def move(state, action):
    r, c = state
    dr, dc = ACTIONS[action]

    nr = r + dr
    nc = c + dc

    if (nr < 0 or nr >= ROWS or
        nc < 0 or nc >= COLS or
        (nr, nc) == OBSTACLE):
        return state

    return (nr, nc)

# Reward function
def reward(state):
    if state == GOAL:
        return 10
    return -1

# Value Iteration
def value_iteration():
    while True:
        delta = 0

        for state in V:
            if state == GOAL or state == OBSTACLE:
                continue

            old_value = V[state]
            best_value = float("-inf")

            for action in ACTIONS:
                next_state = move(state, action)

                value = reward(next_state) + GAMMA * V[next_state]

                best_value = max(best_value, value)

            V[state] = best_value

            delta = max(delta, abs(old_value - V[state]))

        if delta < THETA:
            break

# Generate optimal policy
def get_policy(state):
    if state == GOAL:
        return "GOAL"

    if state == OBSTACLE:
        return "BLOCK"

    best_action = None
    best_value = float("-inf")

    for action in ACTIONS:
        next_state = move(state, action)

        value = reward(next_state) + GAMMA * V[next_state]

        if value > best_value:
            best_value = value
            best_action = action

    return best_action

# Main Program
print("GRID WORLD - VALUE ITERATION")

value_iteration()

print("\nVALUE FUNCTION:")
for r in range(ROWS):
    for c in range(COLS):
        state = (r, c)

        if state == OBSTACLE:
            print(" BLOCK ", end=" ")
        else:
            print("%6.2f" % V[state], end=" ")

    print()

print("\nOPTIMAL POLICY:")
for r in range(ROWS):
    for c in range(COLS):
        state = (r, c)
        print("%7s" % get_policy(state), end=" ")

    print()

print("\nValue Iteration Completed Successfully!")
