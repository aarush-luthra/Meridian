from fastapi import APIRouter

from app.api.routes import (
    analytics,
    auth,
    customers,
    dispatches,
    exports,
    finished_goods,
    inventory,
    production_batches,
    quality,
    raw_material_lots,
    suppliers,
    traceability,
    intake,
)


api_router = APIRouter()
api_router.include_router(auth.router, tags=["auth"])
api_router.include_router(suppliers.router, prefix="/suppliers", tags=["suppliers"])
api_router.include_router(raw_material_lots.router, prefix="/raw-material-lots", tags=["raw-material-lots"])
api_router.include_router(production_batches.router, prefix="/production-batches", tags=["production-batches"])
api_router.include_router(finished_goods.router, prefix="/finished-goods-lots", tags=["finished-goods-lots"])
api_router.include_router(customers.router, prefix="/customers", tags=["customers"])
api_router.include_router(dispatches.router, prefix="/dispatches", tags=["dispatches"])
api_router.include_router(quality.router, tags=["quality"])
api_router.include_router(inventory.router, tags=["inventory"])
api_router.include_router(analytics.router, tags=["analytics"])
api_router.include_router(exports.router, tags=["exports"])
api_router.include_router(traceability.router, prefix="/traceability", tags=["traceability"])
api_router.include_router(intake.router, prefix="/v1/intake", tags=["intake"])
