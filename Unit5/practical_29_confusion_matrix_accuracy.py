# Experiment 29: Accuracy Calculation Using Confusion Matrix

# Given confusion matrix values
TP = 80
TN = 50
FP = 10
FN = 10

# Calculate accuracy
accuracy = (TP + TN) / (TP + TN + FP + FN)

print("Accuracy =", accuracy * 100, "%")
