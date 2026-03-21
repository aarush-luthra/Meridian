import sys
import os
sys.path.insert(0, os.path.abspath('backend'))
from app.services.ml import load_model, evaluate_intake_risk

load_model()
try:
    res = evaluate_intake_risk("Fornecedor Padrao", "Cacau em Pó", "Brasil", 500.0, 12750.0, 14.0)
    print("SUCCESS:", res)
except Exception as e:
    import traceback
    traceback.print_exc()
