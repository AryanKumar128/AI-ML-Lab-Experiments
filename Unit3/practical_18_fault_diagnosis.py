"""Practical 18: IF-THEN rule-based fault diagnosis expert system."""

RULES = [
    ({"battery_low", "engine_not_starting"}, "Weak or discharged battery"),
    ({"fuel_empty", "engine_not_starting"}, "Fuel tank may be empty"),
    ({"engine_overheating", "coolant_low"}, "Low coolant level"),
    ({"strange_noise", "brake_warning"}, "Possible brake system issue"),
]


def main():
    print("VEHICLE FAULT DIAGNOSIS EXPERT SYSTEM")
    print("Enter symptoms separated by commas.")
    print("Examples: battery_low, engine_not_starting")
    symptoms = {item.strip().lower() for item in input("Symptoms: ").split(",") if item.strip()}
    found = False
    for conditions, diagnosis in RULES:
        if conditions.issubset(symptoms):
            print("IF", " AND ".join(sorted(conditions)), "THEN", diagnosis)
            found = True
    if not found:
        print("No matching rule found. More information or professional inspection may be needed.")
    print("Note: Educational demonstration only; do not use as a substitute for a mechanic.")


if __name__ == "__main__":
    main()
