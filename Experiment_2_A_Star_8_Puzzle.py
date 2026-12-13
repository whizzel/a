# Experiment No. 2: A* Search for the 8-Puzzle Problem
from heapq import heappush, heappop
from itertools import count

GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)
INITIAL = (1, 2, 3,
           4, 0, 6,
           7, 5, 8)
GOAL_POS = {tile: index for index, tile in enumerate(GOAL)}


def manhattan_distance(state):
    """Sum tile distances from their goal positions; ignore the blank (0)."""
    distance = 0
    for index, tile in enumerate(state):
        if tile != 0:
            goal_index = GOAL_POS[tile]
            distance += abs(index // 3 - goal_index // 3)
            distance += abs(index % 3 - goal_index % 3)
    return distance


def get_neighbors(state):
    blank = state.index(0)
    row, col = divmod(blank, 3)
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Up, Down, Left, Right
    for dr, dc in moves:
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            other = nr * 3 + nc
            changed = list(state)
            changed[blank], changed[other] = changed[other], changed[blank]
            yield tuple(changed)


def print_path(parent, goal_state):
    path = []
    current = goal_state
    while current is not None:
        path.append(current)
        current = parent[current]
    path.reverse()

    print("\nSolution Path\n")
    for step, state in enumerate(path):
        print("Step", step)
        for start in range(0, 9, 3):
            print(list(state[start:start + 3]))
        print()
    print("Total Moves =", len(path) - 1)


def astar(initial):
    sequence = count()
    frontier = []
    heappush(frontier, (manhattan_distance(initial), 0, next(sequence), initial))
    g_score = {initial: 0}
    parent = {initial: None}

    while frontier:
        _, cost, _, current = heappop(frontier)
        if cost != g_score.get(current):
            continue  # Ignore an outdated priority-queue entry.
        if current == GOAL:
            print_path(parent, current)
            return

        for neighbor in get_neighbors(current):
            new_cost = cost + 1
            if new_cost < g_score.get(neighbor, float("inf")):
                g_score[neighbor] = new_cost
                parent[neighbor] = current
                priority = new_cost + manhattan_distance(neighbor)
                heappush(frontier, (priority, new_cost, next(sequence), neighbor))

    print("No Solution Found")


astar(INITIAL)
