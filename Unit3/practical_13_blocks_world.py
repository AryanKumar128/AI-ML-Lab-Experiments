"""Practical 13: Blocks World - validate stacking states."""

def is_valid_state(state):
    # Each block must be on exactly one support: table or another block.
    blocks = set(state)
    supports = list(state.values())
    if any(support != "table" and support not in blocks for support in supports):
        return False, "A block is placed on an unknown block."

    # No block can support more than one block in this simple Blocks World.
    occupied_supports = [support for support in supports if support != "table"]
    if len(occupied_supports) != len(set(occupied_supports)):
        return False, "A block has more than one block directly on it."

    # A block cannot be on itself, and cycles are not allowed.
    for block in blocks:
        seen = set()
        current = block
        while current != "table":
            if current in seen:
                return False, "A cycle was found in the stacking arrangement."
            seen.add(current)
            current = state[current]
    return True, "The stacking state is valid."


def show_state(state):
    print("\nBlock placements:")
    for block, support in state.items():
        print(f"  {block} is on {support}")


def main():
    print("BLOCKS WORLD VALIDATOR")
    print("Enter each block and what it is on. Use 'table' for the floor.")
    print("Example: A B means A is on B.")
    state = {}
    count = int(input("Number of blocks: "))
    for _ in range(count):
        block = input("Block name: ").strip().upper()
        support = input(f"What is {block} on? ").strip().upper()
        state[block] = support

    show_state(state)
    valid, message = is_valid_state(state)
    print("\nResult:", message)


if __name__ == "__main__":
    main()
