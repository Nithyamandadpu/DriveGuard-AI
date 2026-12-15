
import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import IsolationForest
from sklearn.metrics import classification_report, confusion_matrix

# Load vehicle dataset
data = pd.read_csv("data/vehicle_data.csv")

print("Dataset loaded successfully!")
print("Dataset shape:", data.shape)

# Select sensor features
features = [
    "engine_temp",
    "rpm",
    "oil_pressure",
    "fuel_rate",
    "vibration"
]

X = data[features]
y = data["anomaly"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Train using normal sensor readings only
X_train_normal = X_train[y_train == 0]

model = IsolationForest(
    n_estimators=200,
    contamination=0.05,
    random_state=42
)

model.fit(X_train_normal)

# Predict test readings
predictions = model.predict(X_test)

# Convert predictions:
# -1 means anomaly, 1 means normal
predictions = [1 if p == -1 else 0 for p in predictions]

# Evaluate model
print("\nMODEL PERFORMANCE")
print(classification_report(y_test, predictions))

print("Confusion Matrix:")
print(confusion_matrix(y_test, predictions))

# Save trained model
os.makedirs("models", exist_ok=True)

joblib.dump(model, "models/driveguard_model.pkl")

print("\nAI MODEL TRAINED SUCCESSFULLY!")
print("Model saved inside models/driveguard_model.pkl")
