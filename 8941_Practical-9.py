
# Practical 9: STRIPS Planning
# Blocks World Problem

# Get initial state from user
print("BLOCKS WORLD PLANNING")
print("---------------------")

initial = input(
    "Enter initial block arrangement: "
).upper().split()

goal = input(
    "Enter goal block arrangement: "
).upper().split()

# Validate input
if (not initial or not goal or
        len(initial) != len(set(initial)) or
        len(goal) != len(set(goal)) or
        set(initial) != set(goal)):

    print("Invalid input! Enter the same unique blocks in both states.")

else:

    # Convert arrangement into STRIPS-style facts
    def get_state(blocks):
        state = set()

        for i in range(len(blocks)):
            if i == 0:
                state.add(blocks[i] + "_ON_TABLE")
            else:
                state.add(blocks[i] + "_ON_" + blocks[i-1])

        state.add(blocks[-1] + "_CLEAR")

        return state

    # Create initial and goal states
    current_state = get_state(initial)
    goal_state = get_state(goal)

    print("\nInitial State:", current_state)
    print("Goal State:", goal_state)

    # STRIPS planning
    print("\nPlanning Actions:")

    if initial == goal:
        print("Initial state already matches goal state.")

    else:
        # Generate actions to reach goal
        for i in range(len(initial) - 1, -1, -1):

            block = goal[i]

            if initial[i] != goal[i]:

                if i == 0:
                    action = "MOVE " + block + " TO TABLE"
                else:
                    action = "MOVE " + block + " ON " + goal[i-1]

                print("Action:", action)

        print("\nGoal State Reached!")
        print("Planning Completed Successfully!")
