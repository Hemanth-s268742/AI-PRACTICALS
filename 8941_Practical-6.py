
# Practical 6: Map Coloring using Backtracking
# Constraint Satisfaction Problem (CSP)

# Get regions from user
regions = input("Enter regions separated by space: ").split()

# Get available colors
colors = input("Enter available colors separated by space: ").split()

# Create graph
graph = {}

for region in regions:
    neighbors = input(
        f"Enter neighboring regions of {region}: "
    ).split()

    graph[region] = neighbors

# Store color assignments
color_assignment = {}

# Check consistency
def is_consistent(region, color):
    for neighbor in graph[region]:
        if neighbor in color_assignment:
            if color_assignment[neighbor] == color:
                return False

    return True

# Backtracking algorithm
def backtracking():
    if len(color_assignment) == len(regions):
        return True

    # Select unassigned region
    region = next(
        r for r in regions
        if r not in color_assignment
    )

    # Try each color
    for color in colors:
        if is_consistent(region, color):

            color_assignment[region] = color

            if backtracking():
                return True

            # Backtrack
            del color_assignment[region]

    return False

# Display result
print("\nMAP COLORING RESULT")

if backtracking():
    print("Valid Coloring Found!")

    for region, color in color_assignment.items():
        print(region, ":", color)

else:
    print("No valid coloring exists.")
