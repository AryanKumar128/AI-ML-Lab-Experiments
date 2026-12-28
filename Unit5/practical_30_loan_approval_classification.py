# Experiment 30: Loan Approval Classification
# A simple income-threshold classifier evaluated using precision, recall and F1-score.

from sklearn.metrics import precision_score, recall_score, f1_score

# Actual loan approval labels: 1 = Approved, 0 = Not Approved
actual = [1, 1, 0, 0, 1]
predicted = []

# Applicant incomes
income = [50000, 40000, 20000, 15000, 60000]

# Rule-based prediction
for amount in income:
    if amount >= 30001:
        predicted.append(1)
    else:
        predicted.append(0)

print("Loan Approval:", predicted)
print("Precision:", precision_score(actual, predicted, zero_division=0))
print("Recall:", recall_score(actual, predicted, zero_division=0))
print("F1 Score:", f1_score(actual, predicted, zero_division=0))
