"""Practical 20: Simple Burglary-Alarm Bayesian Network joint probability."""

# Network: Burglary -> Alarm <- Earthquake
# Alarm, JohnCalls and MaryCalls are conditionally related as shown below.

P_B = 0.001
P_E = 0.002
P_A_GIVEN_BE = {
    (True, True): 0.95,
    (True, False): 0.94,
    (False, True): 0.29,
    (False, False): 0.001,
}
P_J_GIVEN_A = {True: 0.90, False: 0.05}
P_M_GIVEN_A = {True: 0.70, False: 0.01}


def joint_probability(b, e, a, j, m):
    p_b = P_B if b else 1 - P_B
    p_e = P_E if e else 1 - P_E
    p_a = P_A_GIVEN_BE[(b, e)]
    p_a = p_a if a else 1 - p_a
    p_j = P_J_GIVEN_A[a]
    p_j = p_j if j else 1 - p_j
    p_m = P_M_GIVEN_A[a]
    p_m = p_m if m else 1 - p_m
    return p_b * p_e * p_a * p_j * p_m


def main():
    print("BURGLARY-ALARM BAYESIAN NETWORK")
    print("Enter yes/no for each event.")
    values = []
    for label in ("Burglary", "Earthquake", "Alarm", "John calls", "Mary calls"):
        values.append(input(f"{label}? ").strip().lower() in ("yes", "y"))
    probability = joint_probability(*values)
    print(f"\nJoint probability = {probability:.8f}")


if __name__ == "__main__":
    main()
