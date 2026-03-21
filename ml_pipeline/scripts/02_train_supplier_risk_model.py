import pandas as pd
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib

PROCESSED_DIR = "data/processed/"
MODELS_DIR = "models/"
os.makedirs(MODELS_DIR, exist_ok=True)

print("1. Loading specific GRN order data...")
df = pd.read_csv(os.path.join(PROCESSED_DIR, "grn_risk_features.csv"))

print("2. Encoding categorical text for the AI...")
# The AI only understands numbers, so we convert text (like "Supplier F004" or "Peru") into distinct columns.
df_encoded = pd.get_dummies(df, columns=['nome_fornecedor', 'tipo_produto', 'pais'])

# Separate the inputs (X) from the target outcome (y)
X = df_encoded.drop(columns=['is_failure'])
y = df_encoded['is_failure']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("3. Training the Random Forest Risk Engine...")
# We use 100 decision trees voting together to spot failure patterns
model = RandomForestClassifier(n_estimators=100, max_depth=8, random_state=42)
model.fit(X_train, y_train)

# Test the model
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print(f"\n--- NEW MODEL METRICS ---")
print(f"Accuracy on unseen future orders: {accuracy * 100:.2f}%")
print("Detailed Report:\n", classification_report(y_test, predictions))

print("\n4. Saving the model and its expected data format...")
joblib.dump(model, os.path.join(MODELS_DIR, "grn_risk_model.pkl"))
joblib.dump(list(X.columns), os.path.join(MODELS_DIR, "grn_risk_columns.pkl")) # Crucial for FastAPI
print("Success! Your AI is now trained on 50,000 individual factory events.")