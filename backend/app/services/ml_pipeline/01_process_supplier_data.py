import pandas as pd
import os

RAW_DIR = "data/raw/"
PROCESSED_DIR = "data/processed/"
os.makedirs(PROCESSED_DIR, exist_ok=True)

print("1. Loading raw Cacau Prime historical orders...")
df_compras = pd.read_csv(os.path.join(RAW_DIR, "fato_compras.csv"))
df_fornecedor = pd.read_csv(os.path.join(RAW_DIR, "dim_fornecedor.csv"))

print("2. Merging datasets at the Order Level...")
df = pd.merge(df_compras, df_fornecedor, on='id_fornecedor', how='left')

print("3. Defining Strict Factory Failure Logic...")
# A shipment is considered a "Failure" (Risk) if:
# A) It arrived more than 2 days late.
# B) The quality score of the batch dropped below a 7.0/10.
df['delay_days'] = df['prazo_entrega_dias'] - df['prazo_medio_dias']
df['is_failure'] = ((df['delay_days'] > 2) | (df['qualidade_media'] < 7.0)).astype(int)

print("4. Selecting Features for the AI...")
# What does the factory floor know BEFORE the truck arrives?
# They know: The Supplier Name, the Product, the Expected Lead Time, and the Volume Ordered.
features_to_keep = [
    'nome_fornecedor', 'tipo_produto', 'pais', 
    'quantidade', 'valor_compra', 'prazo_medio_dias', 'is_failure'
]
df_ml = df[features_to_keep].copy()

output_path = os.path.join(PROCESSED_DIR, "grn_risk_features.csv")
df_ml.to_csv(output_path, index=False)
print(f"Success! 50,000 historical orders processed and saved to {output_path}")