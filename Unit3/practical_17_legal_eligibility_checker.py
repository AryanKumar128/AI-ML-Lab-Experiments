"""Practical 17: Rule-based legal eligibility checker (illustrative rules)."""

def main():
    print("LEGAL ELIGIBILITY CHECKER")
    age = int(input("Enter age: "))
    has_license = input("Do you have a valid driving licence? (yes/no): ").lower() == "yes"
    employed = input("Are you currently employed? (yes/no): ").lower() == "yes"
    print("\nEligibility results:")
    print("Voting:", "Eligible (age 18 or above)" if age >= 18 else "Not eligible (must be at least 18)")
    print("Driving:", "Eligible by age/licence check" if age >= 18 and has_license else "Not eligible by age/licence check")
    print("Employment:", "Currently employed" if employed else "Not currently employed")
    print("\nNote: This is a classroom rule-based example, not legal advice. Actual rules vary by jurisdiction.")


if __name__ == "__main__":
    main()
