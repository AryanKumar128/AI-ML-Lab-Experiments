"""Practical 24: Alpha-Beta Pruning for a game tree."""

def minimax(values, depth, index, maximizing, alpha, beta, stats):
    # values represent the leaf-node utilities of a complete binary tree.
    if depth == 0:
        return values[index]

    if maximizing:
        best = -float("inf")
        for child in range(2):
            value = minimax(values, depth - 1, index * 2 + child,
                            False, alpha, beta, stats)
            best = max(best, value)
            alpha = max(alpha, best)
            if beta <= alpha:
                stats["pruned"] += 1
                break
        return best

    best = float("inf")
    for child in range(2):
        value = minimax(values, depth - 1, index * 2 + child,
                        True, alpha, beta, stats)
        best = min(best, value)
        beta = min(beta, best)
        if beta <= alpha:
            stats["pruned"] += 1
            break
    return best


def main():
    print("ALPHA-BETA PRUNING")
    print("Enter leaf values for a complete binary game tree.")
    depth = int(input("Tree depth (e.g. 2 or 3): "))
    if depth < 1 or depth > 5:
        print("Please choose a depth from 1 to 5.")
        return
    count = 2 ** depth
    values = list(map(int, input(f"Enter {count} space-separated leaf values: ").split()))
    if len(values) != count:
        print(f"Exactly {count} values are required.")
        return
    stats = {"pruned": 0}
    best_value = minimax(values, depth, 0, True, -float("inf"), float("inf"), stats)
    print("Optimal value:", best_value)
    print("Pruning cut-offs:", stats["pruned"])
    print("Alpha-Beta gives the same optimal decision as Minimax while skipping branches.")


if __name__ == "__main__":
    main()
