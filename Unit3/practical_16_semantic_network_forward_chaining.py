"""Practical 16: Semantic Network and forward chaining."""

FACTS = {
    ("is_a", "robin", "bird"),
    ("has", "bird", "wings"),
}
RULES = [
    # If X is a bird, X can fly.
    (("is_a", "?x", "bird"), ("can", "?x", "fly")),
    # If X is a bird, X has wings.
    (("is_a", "?x", "bird"), ("has", "?x", "wings")),
]


def match(pattern, fact):
    bindings = {}
    if len(pattern) != len(fact):
        return None
    for p, value in zip(pattern, fact):
        if p.startswith("?"):
            if p in bindings and bindings[p] != value:
                return None
            bindings[p] = value
        elif p != value:
            return None
    return bindings


def forward_chain(facts, rules):
    facts = set(facts)
    changed = True
    while changed:
        changed = False
        for condition, conclusion in rules:
            for fact in list(facts):
                bindings = match(condition, fact)
                if bindings is not None:
                    new_fact = tuple(bindings.get(item, item) for item in conclusion)
                    if new_fact not in facts:
                        facts.add(new_fact)
                        changed = True
    return facts


def main():
    print("SEMANTIC NETWORK")
    print("Initial facts:")
    for fact in sorted(FACTS):
        print(" ", fact)
    all_facts = forward_chain(FACTS, RULES)
    print("\nFacts after forward chaining:")
    for fact in sorted(all_facts):
        print(" ", fact)


if __name__ == "__main__":
    main()
