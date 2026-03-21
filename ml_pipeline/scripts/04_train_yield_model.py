import pandas as pd
import os
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

# Define paths
PROCESSED_DIR = "data/processed/"
MODELS_DIR = "models/"

os.makedirs(MODELS_DIR, exist_ok=True)

print("1. Loading processed production features...")
try:
    df = pd.read_csv(os.path.join(PROCESSED_DIR, "production_yield_features.csv"))
except FileNotFoundError:
    print("Error: production_yield_features.csv not found. Run script 03 first.")
    exit()

print("2. Preparing data for Machine Learning...")
# Features (X): What the production manager knows BEFORE starting the machine
# We will use the planned quantity and the scheduled time to predict the outcome.
X = df[['quantidade_planejada', 'tempo_producao_horas']]

# Target (y): The actual yield percentage we want the AI to predict
y = df['yield_percentage']

# Split data into training (80%) and testing (20%)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("3. Training the Random Forest Regressor...")
# Initialize and train the model. Using 100 trees is a solid baseline for accuracy vs speed.
model = RandomForestRegressor(n_estimators=100, max_depth=5, random_state=42)
model.fit(X_train, y_train)

# Test the model's accuracy on unseen data
predictions = model.predict(X_test)
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print(f"Model Performance:")
print(f"- Mean Absolute Error: {mae:.2f}% (On average, our prediction is off by this percentage)")
print(f"- R-squared Score: {r2:.2f} (How well the model explains the variance in yield)")

print("4. Saving the trained Yield Predictor model...")
model_path = os.path.join(MODELS_DIR, "batch_yield_model.pkl")
joblib.dump(model, model_path)

print(f"Success! Model saved to {model_path}.")
print("Meridian's backend can now predict batch yields before the machines turn on.")