import pandas as pd
import os

# Define paths
RAW_DIR = "data/raw/"
PROCESSED_DIR = "data/processed/"

print("1. Loading raw Cacau Prime sales data...")
try:
    # We need Sales (vendas), Products (produto), and Time (tempo)
    df_vendas = pd.read_csv(os.path.join(RAW_DIR, "fato_vendas.csv"))
    df_produto = pd.read_csv(os.path.join(RAW_DIR, "dim_produto.csv"))
    df_tempo = pd.read_csv(os.path.join(RAW_DIR, "dim_tempo.csv"))
except FileNotFoundError:
    print("Error: Could not find the required CSV files in data/raw/")
    print("Make sure you have: fato_vendas.csv, dim_produto.csv, and dim_tempo.csv")
    exit()

print("2. Merging datasets to build the sales timeline...")
# Merge sales with the exact date (id_tempo)
df_merged = pd.merge(df_vendas, df_tempo, on="id_tempo", how="left")
# Merge the result with product details (id_produto)
df_merged = pd.merge(df_merged, df_produto, on="id_produto", how="left")

print("3. Aggregating daily sales into weekly demand...")
try:
    # Convert the date column to actual Pandas datetime objects
    df_merged['data'] = pd.to_datetime(df_merged['data'])
    
    # For manufacturing, it is usually best to forecast by the week (Monday-Sunday)
    # We will group by Product and the Year/Week combination, summing up the quantity sold
    weekly_demand = df_merged.groupby(['nome_produto', 'ano', 'semana_ano']).agg({
        'quantidade': 'sum'  # Total units sold that week
    }).reset_index()
    
    # Rename columns to clear English for our Machine Learning model
    weekly_demand.columns = ['Product_Name', 'Year', 'Week_of_Year', 'Total_Weekly_Sales']
    
    # Sort the data chronologically so the Time-Series model can learn the timeline
    weekly_demand = weekly_demand.sort_values(by=['Product_Name', 'Year', 'Week_of_Year'])
    
    print("4. Creating Time-Series Lags (Historical context)...")
    # To predict NEXT week's sales, the AI needs to know LAST week's sales.
    # We create a 'Lag' column which shifts the sales data down by 1 row per product.
    weekly_demand['Previous_Week_Sales'] = weekly_demand.groupby('Product_Name')['Total_Weekly_Sales'].shift(1)
    
    # Drop the very first week for each product since it won't have a "Previous Week" to look at
    weekly_demand = weekly_demand.dropna()

    print("5. Saving processed demand data...")
    output_path = os.path.join(PROCESSED_DIR, "weekly_sales_demand.csv")
    weekly_demand.to_csv(output_path, index=False)
    print(f"Success! Weekly timeline ready for ML training at: {output_path}")

except KeyError as e:
    print(f"\nKeyError: The column {e} was not found.")
    print("Please check data_dictionary.csv for the correct Portuguese column names.")