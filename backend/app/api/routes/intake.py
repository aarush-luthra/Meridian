from fastapi import APIRouter
from pydantic import BaseModel
from app.services.ml import evaluate_intake_risk

router = APIRouter()

class IntakeRiskRequest(BaseModel):
    nome_fornecedor: str
    tipo_produto: str
    pais: str
    quantidade: float
    valor_compra: float
    prazo_medio_dias: float

@router.post("/evaluate-risk")
def evaluate_risk(payload: IntakeRiskRequest):
    result = evaluate_intake_risk(
        nome_fornecedor=payload.nome_fornecedor,
        tipo_produto=payload.tipo_produto,
        pais=payload.pais,
        quantidade=payload.quantidade,
        valor_compra=payload.valor_compra,
        prazo_medio_dias=payload.prazo_medio_dias
    )
    return result
