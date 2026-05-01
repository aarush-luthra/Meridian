from datetime import UTC, datetime
from pathlib import Path

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy.orm import Session, joinedload

from app.api.deps import get_current_user
from app.core.config import settings
from app.db.session import get_db
from app.models.lot_document import LotDocument
from app.models.qc_result import QCResult
from app.models.raw_material_lot import RawMaterialLot
from app.schemas.quality import DocumentRead, QCResultCreate, QCResultRead


router = APIRouter(prefix="/quality")


@router.get("/qc-results", response_model=list[QCResultRead])
def list_qc_results(
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> list[QCResultRead]:
    results = (
        db.query(QCResult)
        .options(joinedload(QCResult.raw_material_lot))
        .order_by(QCResult.test_date.desc(), QCResult.id.desc())
        .all()
    )
    return [
        QCResultRead(
            id=item.id,
            raw_material_lot_id=item.raw_material_lot_id,
            raw_material_lot_code=item.raw_material_lot.lot_id,
            ingredient_name=item.raw_material_lot.ingredient_name,
            tested_by=item.tested_by,
            test_date=item.test_date,
            status=item.status,
            parameters_checked=item.parameters_checked,
            remarks=item.remarks,
            hold_reason=item.hold_reason,
            is_released=item.is_released,
            released_at=item.released_at,
        )
        for item in results
    ]


@router.post(
    "/qc-results", response_model=QCResultRead, status_code=status.HTTP_201_CREATED
)
def create_qc_result(
    payload: QCResultCreate,
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> QCResultRead:
    raw_material_lot = db.get(RawMaterialLot, payload.raw_material_lot_id)
    if raw_material_lot is None:
        raise HTTPException(status_code=404, detail="Raw material lot not found")
    qc_result = QCResult(**payload.model_dump())
    db.add(qc_result)
    db.commit()
    db.refresh(qc_result)
    return QCResultRead(
        id=qc_result.id,
        raw_material_lot_id=qc_result.raw_material_lot_id,
        raw_material_lot_code=raw_material_lot.lot_id,
        ingredient_name=raw_material_lot.ingredient_name,
        tested_by=qc_result.tested_by,
        test_date=qc_result.test_date,
        status=qc_result.status,
        parameters_checked=qc_result.parameters_checked,
        remarks=qc_result.remarks,
        hold_reason=qc_result.hold_reason,
        is_released=qc_result.is_released,
        released_at=qc_result.released_at,
    )


@router.post("/qc-results/{qc_result_id}/release", response_model=QCResultRead)
def release_qc_hold(
    qc_result_id: int,
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> QCResultRead:
    qc_result = (
        db.query(QCResult)
        .options(joinedload(QCResult.raw_material_lot))
        .filter(QCResult.id == qc_result_id)
        .first()
    )
    if qc_result is None:
        raise HTTPException(status_code=404, detail="QC result not found")
    qc_result.is_released = True
    qc_result.released_at = datetime.now(UTC)
    qc_result.status = "released"
    db.commit()
    db.refresh(qc_result)
    return QCResultRead(
        id=qc_result.id,
        raw_material_lot_id=qc_result.raw_material_lot_id,
        raw_material_lot_code=qc_result.raw_material_lot.lot_id,
        ingredient_name=qc_result.raw_material_lot.ingredient_name,
        tested_by=qc_result.tested_by,
        test_date=qc_result.test_date,
        status=qc_result.status,
        parameters_checked=qc_result.parameters_checked,
        remarks=qc_result.remarks,
        hold_reason=qc_result.hold_reason,
        is_released=qc_result.is_released,
        released_at=qc_result.released_at,
    )


@router.get("/documents", response_model=list[DocumentRead])
def list_documents(
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> list[DocumentRead]:
    documents = (
        db.query(LotDocument)
        .options(joinedload(LotDocument.raw_material_lot))
        .order_by(LotDocument.uploaded_at.desc(), LotDocument.id.desc())
        .all()
    )
    return [
        DocumentRead(
            id=item.id,
            raw_material_lot_id=item.raw_material_lot_id,
            raw_material_lot_code=item.raw_material_lot.lot_id,
            document_type=item.document_type,
            file_name=item.file_name,
            file_path=item.file_path,
            uploaded_at=item.uploaded_at,
        )
        for item in documents
    ]


@router.post(
    "/documents", response_model=DocumentRead, status_code=status.HTTP_201_CREATED
)
async def upload_document(
    raw_material_lot_id: int = Form(...),
    document_type: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    _: object = Depends(get_current_user),
) -> DocumentRead:
    raw_material_lot = db.get(RawMaterialLot, raw_material_lot_id)
    if raw_material_lot is None:
        raise HTTPException(status_code=404, detail="Raw material lot not found")

    storage_dir = (
        Path(settings.local_storage_path) / "lot_documents" / raw_material_lot.lot_id
    )
    storage_dir.mkdir(parents=True, exist_ok=True)
    destination = storage_dir / file.filename
    content = await file.read()
    destination.write_bytes(content)

    document = LotDocument(
        raw_material_lot_id=raw_material_lot_id,
        document_type=document_type,
        file_name=file.filename,
        file_path=str(destination.resolve()),
    )
    db.add(document)
    db.commit()
    db.refresh(document)
    return DocumentRead(
        id=document.id,
        raw_material_lot_id=document.raw_material_lot_id,
        raw_material_lot_code=raw_material_lot.lot_id,
        document_type=document.document_type,
        file_name=document.file_name,
        file_path=document.file_path,
        uploaded_at=document.uploaded_at,
    )
