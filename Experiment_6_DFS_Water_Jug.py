# Experiment No. 6: DFS for the Water Jug Problem

CAPACITY_4 = 4
CAPACITY_3 = 3
START = (0, 0)  # (amount in 4-litre jug, amount in 3-litre jug)


def successors(state):
    x, y = state
    result = []

    # Fill either jug.
    result.append(("Fill 4-litre jug", (CAPACITY_4, y)))
    result.append(("Fill 3-litre jug", (x, CAPACITY_3)))
    # Empty either jug.
    result.append(("Empty 4-litre jug", (0, y)))
    result.append(("Empty 3-litre jug", (x, 0)))
    # Pour from 4-litre jug to 3-litre jug.
    amount = min(x, CAPACITY_3 - y)
    result.append(("Pour 4-litre jug -> 3-litre jug", (x - amount, y + amount)))
    # Pour from 3-litre jug to 4-litre jug.
    amount = min(y, CAPACITY_4 - x)
    result.append(("Pour 3-litre jug -> 4-litre jug", (x + amount, y - amount)))

    # Avoid no-op transitions, which do not change the state.
    return [(action, nxt) for action, nxt in result if nxt != state]


def dfs(start):
    stack = [start]
    parent = {start: None}
    action_to_state = {}
    visited = set()

    while stack:
        state = stack.pop()
        if state in visited:
            continue
        visited.add(state)

        if state[0] == 2:
            path = []
            current = state
            while current is not None:
                path.append(current)
                current = parent[current]
            path.reverse()
            actions = [action_to_state[s] for s in path[1:]]
            return path, actions

        # Push unvisited successors. Because this is a stack, the last successor
        # listed is explored first, as in standard DFS.
        for action, next_state in successors(state):
            if next_state not in visited and next_state not in parent:
                parent[next_state] = state
                action_to_state[next_state] = action
                stack.append(next_state)

    return None, None


print("Water Jug Problem using DFS")
print("Jug capacities: 4 litres and 3 litres")
print("Initial State:", START)
print("Goal: the 4-litre jug must contain exactly 2 litres.\n")
path, actions = dfs(START)
if path is None:
    print("No solution found.")
else:
    print("Solution Path:")
    for index, state in enumerate(path):
        if index == 0:
            print(f"Step {index}: {state} (Start)")
        else:
            print(f"Step {index}: {state} ({actions[index - 1]})")
    print("\nGoal Reached:", path[-1])
