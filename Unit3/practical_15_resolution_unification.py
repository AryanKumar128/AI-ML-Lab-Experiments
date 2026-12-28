"""Practical 15: Basic first-order unification and resolution demonstration.

This educational program supports simple predicates with constants/variables,
such as Parent(x, john). It demonstrates unification and one resolution step.
"""

import re


def parse_literal(text):
    text = text.strip()
    negated = text.startswith("~")
    if negated:
        text = text[1:].strip()
    match = re.fullmatch(r"([A-Za-z][A-Za-z0-9_]*)\((.*)\)", text)
    if not match:
        raise ValueError("Use predicate notation like Parent(x, john).")
    predicate = match.group(1)
    args = [arg.strip() for arg in match.group(2).split(",") if arg.strip()]
    return negated, predicate, args


def is_variable(term):
    return term and term[0].islower()


def unify(args1, args2):
    if len(args1) != len(args2):
        return None
    substitution = {}
    for left, right in zip(args1, args2):
        left = substitution.get(left, left)
        right = substitution.get(right, right)
        if left == right:
            continue
        if is_variable(left):
            substitution[left] = right
        elif is_variable(right):
            substitution[right] = left
        else:
            return None
    return substitution


def resolve(literal1, literal2):
    neg1, pred1, args1 = parse_literal(literal1)
    neg2, pred2, args2 = parse_literal(literal2)
    if pred1 != pred2 or neg1 == neg2:
        return None
    return unify(args1, args2)


def main():
    print("UNIFICATION AND RESOLUTION")
    print("Example: Parent(x, john) and ~Parent(mary, john)")
    first = input("Enter first literal: ")
    second = input("Enter second literal: ")
    try:
        result = resolve(first, second)
        if result is None:
            print("Resolution is not possible: predicates/signs do not match or terms conflict.")
        else:
            print("Unification successful.")
            print("Substitution:", result if result else "No substitution needed")
            print("The complementary literals resolve to the empty clause (one resolution step).")
    except ValueError as error:
        print("Input error:", error)


if __name__ == "__main__":
    main()
