"""Practical 21: Rule-based uncertain reasoning with confidence values."""

RULES = [
    ("fever", "flu", 0.6),
    ("cough", "flu", 0.5),
    ("sneezing", "cold", 0.7),
    ("sore_throat", "cold", 0.6),
]


def main():
    print("UNCERTAIN REASONING WITH CONFIDENCE VALUES")
    symptoms = {s.strip().lower() for s in input("Enter observations (comma-separated): ").split(",")}
    scores = {}
    for condition, conclusion, weight in RULES:
        if condition in symptoms:
            scores[conclusion] = 1 - (1 - scores.get(conclusion, 0)) * (1 - weight)
    if not scores:
        print("No rule matched the observations.")
    else:
        print("Possible conclusions (combined confidence score):")
        for conclusion, score in sorted(scores.items(), key=lambda item: item[1], reverse=True):
            print(f"- {conclusion}: {score:.2f}")
    print("These scores are illustrative rule weights, not medical probabilities.")


if __name__ == "__main__":
    main()
