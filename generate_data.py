
import pandas as pd
import numpy as np
import os

# Make results reproducible
np.random.seed(42)

# Generate normal vehicle sensor readings
n = 5000

data = pd.DataFrame({
    "engine_temp": np.random.normal(90, 8, n),
    "rpm": np.random.normal(2500, 500, n),
    "oil_pressure": np.random.normal(40, 5, n),
    "fuel_rate": np.random.normal(8, 2, n),
    "vibration": np.random.normal(2, 0.5, n)
})

# Label all readings as normal initially
data["anomaly"] = 0

# Add unusual readings for model training and evaluation
anomaly_count = 250
indices = np.random.choice(data.index, anomaly_count, replace=False)

data.loc[indices, "engine_temp"] = np.random.uniform(115, 140, anomaly_count)
data.loc[indices, "oil_pressure"] = np.random.uniform(5, 15, anomaly_count)
data.loc[indices, "vibration"] = np.random.uniform(6, 10, anomaly_count)
data.loc[indices, "anomaly"] = 1

# Create data folder if needed
os.makedirs("data", exist_ok=True)

# Save dataset
data.to_csv("data/vehicle_data.csv", index=False)

print("Vehicle dataset generated successfully!")
print(data.head())
print("\nDataset shape:", data.shape)
print("\nAnomaly counts:")
print(data["anomaly"].value_counts())
