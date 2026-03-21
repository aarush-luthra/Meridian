import pandas as pd
import os
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
import joblib

# Define paths
PROCESSED_DIR = "data/processed/"
MODELS_DIR = "models/"

os.makedirs(MODELS_DIR, exist_ok=True)

print("1. Loading weekly demand data...")
try:
    df = pd.read_csv(os.path.join(PROCESSED_DIR, "weekly_sales_demand.csv"))
except FileNotFoundError:
    print("Error: weekly_sales_demand.csv not found. Run script 05 first.")
    exit()

print("2. Preparing features for ML...")
# To help the AI understand different products, we need to convert the text names 
# (like "SKU_001") into mathematical columns (One-Hot Encoding)
df_encoded = pd.get_dummies(df, columns=['Product_Name'])

# Features (X): What the AI uses to predict the future
# We drop the actual target (Total_Weekly_Sales) and the Year (since we want it to generalize)
X = df_encoded.drop(columns=['Total_Weekly_Sales', 'Year'])

# Target (y): What the AI is trying to predict (Next week's exact sales volume)
y = df_encoded['Total_Weekly_Sales']

# Split data: 80% for learning, 20% for testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("3. Training the Demand Forecasting Model...")
# Initialize the model
model = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
model.fit(X_train, y_train)

# Test accuracy
predictions = model.predict(X_test)
mae = mean_absolute_error(y_test, predictions)

print(f"Model Performance:")
print(f"- Mean Absolute Error: {mae:.2f} units")
print(f"(On average, our prediction is off by roughly {int(mae)} jars/units per week)")

print("4. Saving the model and product encoders...")
model_path = os.path.join(MODELS_DIR, "demand_forecast_model.pkl")
joblib.dump(model, model_path)

# We also save the exact column structure so FastAPI knows how to format incoming requests
columns_path = os.path.join(MODELS_DIR, "demand_model_columns.pkl")
joblib.dump(X.columns, columns_path)

print(f"Success! Model saved to {model_path}.")
print("Meridian can now actively tell the factory exactly how much to produce next week.")