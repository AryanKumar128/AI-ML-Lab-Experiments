"""Practical 19: Conditional and posterior probabilities using Bayes' theorem."""

def main():
    print("BAYES' THEOREM - MEDICAL TEST EXAMPLE")
    prevalence = float(input("Prior probability of condition (0 to 1): "))
    sensitivity = float(input("P(positive test | condition) (0 to 1): "))
    specificity = float(input("P(negative test | no condition) (0 to 1): "))
    if not all(0 <= x <= 1 for x in (prevalence, sensitivity, specificity)):
        print("All probabilities must be between 0 and 1.")
        return

    p_positive = sensitivity * prevalence + (1 - specificity) * (1 - prevalence)
    p_negative = (1 - sensitivity) * prevalence + specificity * (1 - prevalence)
    posterior_positive = (sensitivity * prevalence / p_positive) if p_positive else 0
    posterior_negative = ((1 - sensitivity) * prevalence / p_negative) if p_negative else 0

    print(f"\nP(positive test) = {p_positive:.4f}")
    print(f"P(negative test) = {p_negative:.4f}")
    print(f"P(condition | positive) = {posterior_positive:.4f}")
    print(f"P(condition | negative) = {posterior_negative:.4f}")


if __name__ == "__main__":
    main()
