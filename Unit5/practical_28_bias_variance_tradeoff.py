# Experiment 28: Demonstrate the Bias-Variance Tradeoff
# Test a decision tree regressor with different model complexities.

import numpy as np
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_squared_error

# Student Study Hours and Internal Marks
X = np.array([[1], [2], [3], [4], [5],
              [6], [7], [8], [9], [10]])

y = np.array([10, 15, 18, 22, 25,
              28, 32, 35, 38, 42])

# Different Model Complexities
depths = [1, 2, 5]

for depth in depths:
    model = DecisionTreeRegressor(max_depth=depth, random_state=0)
    model.fit(X, y)

    prediction = model.predict(X)
    error = mean_squared_error(y, prediction)

    print("\\nModel Complexity:", depth)
    print("Actual Marks:", y)
    print("Predicted Marks:", prediction)
    print("Mean Squared Error:", round(error, 2))
