from fastapi import APIRouter, Depends, HTTPException, Query
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import Optional
from app.database import get_db
from app.utils.auth import get_current_user
from app.controllers.case_controller import CaseController
from app.models.schemas.case import CaseCreateSchema, CaseUpdateSchema, CaseListParams

router = APIRouter(prefix="/cases", tags=["Cases"])


@router.post("")
async def create_case(
    body: CaseCreateSchema,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = CaseController(db)
    return await controller.create_case(body, current_user)


@router.get("")
async def list_cases(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    status: Optional[str] = Query(None),
    case_type: Optional[str] = Query(None),
    assigned_attorney: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    params = CaseListParams(
        page=page,
        limit=limit,
        status=status,
        case_type=case_type,
        assigned_attorney=assigned_attorney,
        search=search,
    )
    controller = CaseController(db)
    return await controller.list_cases(params, current_user)


@router.get("/{case_id}")
async def get_case(
    case_id: str,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = CaseController(db)
    return await controller.get_case(case_id, current_user)


@router.put("/{case_id}")
async def update_case(
    case_id: str,
    body: CaseUpdateSchema,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = CaseController(db)
    return await controller.update_case(case_id, body, current_user)


# --- UC-03 Stub: Upload/Manage Documents ---
@router.post("/{case_id}/documents")
async def upload_document(case_id: str):
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )


@router.get("/{case_id}/documents")
async def list_documents(case_id: str):
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )


# --- UC-04 Stub: Access Audit Trail ---
@router.get("/{case_id}/audit-trail")
async def get_audit_trail(case_id: str):
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )
