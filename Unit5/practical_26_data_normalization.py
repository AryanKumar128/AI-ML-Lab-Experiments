# Experiment 26: Min-Max Scaling and Standardization

import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# Create data
data = pd.DataFrame({"Marks": [20, 40, 60, 80, 100]})

# Min-Max Scaling
min_max_scaler = MinMaxScaler()
print("Min-Max Scaling:")
print(min_max_scaler.fit_transform(data))

# Standardization
standard_scaler = StandardScaler()
print("Standardization:")
print(standard_scaler.fit_transform(data))
