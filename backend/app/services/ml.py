import joblib
import os
import logging
import pandas as pd

logger = logging.getLogger(__name__)

ml_model = None
ml_columns = None

def load_model():
    global ml_model, ml_columns
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    model_path = os.path.join(base_dir, "ml_pipeline", "models", "grn_risk_model.pkl")
    cols_path = os.path.join(base_dir, "ml_pipeline", "models", "grn_risk_columns.pkl")
    
    try:
        if os.path.exists(model_path) and os.path.exists(cols_path):
            ml_model = joblib.load(model_path)
            ml_columns = joblib.load(cols_path)
            logger.info(f"Successfully loaded GRN Risk ML model and columns")
        else:
            logger.warning("GRN Risk Model files not found. Run ML training script 2.")
    except Exception as e:
        logger.error(f"Failed to load ML model: {e}")

def evaluate_intake_risk(nome_fornecedor: str, tipo_produto: str, pais: str, quantidade: float, valor_compra: float, prazo_medio_dias: float) -> dict:
    if ml_model is None or ml_columns is None:
        logger.warning("Model not loaded, skipping risk prediction.")
        return {"risk_detected": False, "confidence_score": 0.0}
    
    input_data = {
        'nome_fornecedor': [nome_fornecedor],
        'tipo_produto': [tipo_produto],
        'pais': [pais],
        'quantidade': [quantidade],
        'valor_compra': [valor_compra],
        'prazo_medio_dias': [prazo_medio_dias]
    }
    df = pd.DataFrame(input_data)
    
    df_encoded = pd.get_dummies(df, columns=['nome_fornecedor', 'tipo_produto', 'pais']).astype(int)
    
    df_aligned = pd.DataFrame(0, index=[0], columns=ml_columns)
    
    for col in df_encoded.columns:
        if col in df_aligned.columns:
            df_aligned.at[0, col] = df_encoded.at[0, col]
            
    prediction = ml_model.predict(df_aligned)[0]
    
    risk_detected = bool(prediction == 1)
    message = "⚠️ AI Warning: High Probability of Delay or QC Failure." if risk_detected else "AI Clearance: Low Risk. Intake Logged."
    
    return {
        "risk_detected": risk_detected,
        "message": message
    }
