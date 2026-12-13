# Experiment No. 3: Adversarial Search with Alpha-Beta Pruning
from math import inf

# Example game tree from the practical manual. Each root move leads to a MIN node.
GAME_TREE = {"A": [3, 5], "B": [2, 9]}
leaves_evaluated = 0
leaves_pruned = 0


def count_leaves(node):
    if isinstance(node, (int, float)):
        return 1
    return sum(count_leaves(child) for child in node)


def alpha_beta(node, maximizing_player, alpha, beta):
    """Recursively evaluate a game tree and prune branches that cannot win."""
    global leaves_evaluated, leaves_pruned
    if isinstance(node, (int, float)):
        leaves_evaluated += 1
        print(f"  Evaluate leaf {node}")
        return node

    if maximizing_player:
        value = -inf
        for index, child in enumerate(node):
            value = max(value, alpha_beta(child, False, alpha, beta))
            alpha = max(alpha, value)
            if alpha >= beta:
                remaining = node[index + 1:]
                pruned = sum(count_leaves(item) for item in remaining)
                leaves_pruned += pruned
                if remaining:
                    print(f"  Alpha ({alpha}) >= beta ({beta}); prune remaining subtree {remaining}")
                break
        return value

    value = inf
    for index, child in enumerate(node):
        value = min(value, alpha_beta(child, True, alpha, beta))
        beta = min(beta, value)
        if alpha >= beta:
            remaining = node[index + 1:]
            pruned = sum(count_leaves(item) for item in remaining)
            leaves_pruned += pruned
            if remaining:
                print(f"  Alpha ({alpha}) >= beta ({beta}); prune remaining subtree {remaining}")
            break
    return value


alpha = -inf
best_move, best_value = None, -inf
for move, subtree in GAME_TREE.items():
    print(f"Evaluating node {move} (MIN):")
    value = alpha_beta(subtree, False, alpha, inf)
    print(f"Value of {move} = {value}\n")
    if value > best_value:
        best_move, best_value = move, value
    alpha = max(alpha, best_value)

print("Optimal move for MAX:", best_move)
print("Minimax value:", best_value)
print("Leaves evaluated:", leaves_evaluated)
print("Leaves pruned:", leaves_pruned)
