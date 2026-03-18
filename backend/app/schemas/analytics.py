from pydantic import BaseModel


class AnalyticsDashboard(BaseModel):
    expiring_lots: list[dict]
    supplier_quality_scores: list[dict]
    batch_yield_analysis: list[dict]
    dispatch_trends: list[dict]
