from fastapi import APIRouter, HTTPException
from models.repair import *

router = APIRouter(prefix="/repairs", tags=["수리"])

repairs = [
    Repair(
        id=1,
        customer="김하늘",
        contact="010-0000-0001",
        device=Device.phone,
        symptom="화면이 깨졌어요",
        status=RepairStatus.done,
        part_price=80000,
    ),
    Repair(
        id=2,
        customer="이바다",
        contact="010-0000-0002",
        device=Device.laptop,
        symptom="전원이 안 켜져요",
        status=RepairStatus.repairing,
        part_price=120000,
    ),
    Repair(
        id=3,
        customer="박나무",
        contact="010-0000-0003",
        device=Device.tablet,
        symptom="충전이 안 돼요",
        status=RepairStatus.received,
        part_price=0,
    ),
    Repair(
        id=4,
        customer="최구름",
        contact="010-0000-0004",
        device=Device.laptop,
        symptom="키보드가 안 눌려요",
        status=RepairStatus.done,
        part_price=45000,
    ),
    Repair(
        id=5,
        customer="정별",
        contact="010-0000-0005",
        device=Device.phone,
        symptom="배터리가 빨리 닳아요",
        status=RepairStatus.received,
        part_price=0,
    ),
]

@router.get("/", summary="수리 목록 조회", response_model=list[RepairOut])
def read_repairs() -> list[Repair]:
    return repairs

@router.get("/{repair_id}", summary="수리 단건 조회", response_model=RepairOut)
def read_repair(repair_id: int) -> Repair:
    for repair in repairs:
        if repair.id == repair_id:
            return repair
        
    raise HTTPException(404, f"{repair_id}번 접수가 없어요")