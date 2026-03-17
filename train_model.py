import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder

print("Loading dataset...")

data = pd.read_csv("dataset.csv")

print("Cleaning data...")

# Remove timestamp column
if 'Timestamp' in data.columns:
    data = data.drop(columns=['Timestamp'])

# Replace infinity values
data.replace([np.inf, -np.inf], np.nan, inplace=True)

# Remove rows with NaN
data.dropna(inplace=True)

print("Encoding labels...")

le = LabelEncoder()
data['Label'] = le.fit_transform(data['Label'])

X = data.drop(columns=['Label'])
y = data['Label']

print("Splitting dataset...")

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training model...")

model = RandomForestClassifier(
    n_estimators=120,
    max_depth=20,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("Model Accuracy:", accuracy * 100)

print("Saving model...")

joblib.dump(model, "intrusion_model.pkl")

print("Model saved successfully.")