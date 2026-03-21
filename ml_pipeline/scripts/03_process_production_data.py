import pandas as pd
import os
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

RAW_DIR = "data/raw/"
MODELS_DIR = "models/"
os.makedirs(MODELS_DIR, exist_ok=True)

print("1. Loading Production and Product Master Data...")
df_prod = pd.read_csv(os.path.join(RAW_DIR, "fato_producao.csv"))
df_produto = pd.read_csv(os.path.join(RAW_DIR, "dim_produto.csv"))

# Merge to get product details (categories, weight, etc.)
df = pd.merge(df_prod, df_produto, on="id_produto", how="left")

print("2. Feature Engineering for Yield Prediction...")
# Instead of predicting a derived 'Planned Quantity', let's predict the actual target: 
# What will the Scrap Percentage (taxa_sucata_pct) be for this batch?
# The inverse of scrap is our Yield! (Yield = 100 - Scrap)

target_col = 'taxa_sucata_pct' # Assuming this is the exact column name based on your logs

# What features dictate scrap? Product type, category, and production quantity.
# We will One-Hot Encode the categorical data
features = ['qtde_produzida', 'categoria', 'linha', target_col]
df_ml = df[features].dropna()

# Encode text columns
df_encoded = pd.get_dummies(df_ml, columns=['categoria', 'linha'])

print("3. Training the Yield AI...")
X = df_encoded.drop(columns=[target_col])
y = df_encoded[target_col]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Use Random Forest Regressor
model = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
model.fit(X_train, y_train)

preds = model.predict(X_test)
mae = mean_absolute_error(y_test, preds)
r2 = r2_score(y_test, preds)

print("\n--- YIELD MODEL METRICS ---")
print(f"Mean Absolute Error (Scrap %): {mae:.2f}%")
print(f"R-squared (R2) Score: {r2:.4f}")

print("\n4. Saving the Model...")
joblib.dump(model, os.path.join(MODELS_DIR, "batch_yield_model.pkl"))
joblib.dump(list(X.columns), os.path.join(MODELS_DIR, "batch_yield_columns.pkl"))
print("Success! Your Yield Predictor is updated.")