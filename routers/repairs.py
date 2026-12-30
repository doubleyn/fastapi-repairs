from fastapi import APIRouter, HTTPException
from models.repairs import *

router = APIRouter(prefix="/repairs", tags=["수리"])

@router.get("/", summary="수리 목록 조회", response_model=list[RepairOut])
def read_repairs() -> list[Repair]:
    return repairs

@router.get("/{repair_id}", summary="수리 단건 조회", response_model=RepairOut)
def read_repair(repair_id: int) -> Repair:
    for repair in repairs:
        if repair.id == repair_id:
            return repair
        
    raise HTTPException(404, f"{repair_id}번 접수가 없어요")