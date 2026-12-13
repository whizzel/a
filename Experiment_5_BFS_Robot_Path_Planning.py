# Experiment No. 5: BFS for Robot Path Planning
from collections import deque

# 0 = free cell, 1 = obstacle (grid copied from the practical manual)
GRID = [
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 0, 1, 0],
]
START = (0, 0)
GOAL = (4, 4)
MOVES = [(-1, 0, "Up"), (1, 0, "Down"), (0, -1, "Left"), (0, 1, "Right")]


def bfs(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    queue = deque([start])
    parent = {start: None}
    action_used = {}

    while queue:
        current = queue.popleft()
        if current == goal:
            path = []
            actions = []
            while current is not None:
                path.append(current)
                if current in action_used:
                    actions.append(action_used[current])
                current = parent[current]
            path.reverse()
            actions.reverse()
            return path, actions

        r, c = current
        for dr, dc, action in MOVES:
            nr, nc = r + dr, c + dc
            neighbor = (nr, nc)
            if (0 <= nr < rows and 0 <= nc < cols
                    and grid[nr][nc] == 0 and neighbor not in parent):
                parent[neighbor] = current
                action_used[neighbor] = action
                queue.append(neighbor)

    return None, None


def display_grid(grid, start, goal):
    for r, row in enumerate(grid):
        cells = []
        for c, value in enumerate(row):
            position = (r, c)
            if position == start:
                cells.append("S")
            elif position == goal:
                cells.append("G")
            else:
                cells.append("#" if value == 1 else ".")
        print(" ".join(cells))


print("Robot Path Planning using BFS")
print("Grid (S = Start, G = Goal, # = Obstacle, . = Free):")
display_grid(GRID, START, GOAL)
path, actions = bfs(GRID, START, GOAL)

if path is None:
    print("No path exists.")
else:
    print("\nShortest Path Coordinates:")
    print(" -> ".join(map(str, path)))
    print("Moves:", " -> ".join(actions))
    print("Total Moves:", len(path) - 1)
