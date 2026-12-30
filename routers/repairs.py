from fastapi import APIRouter, HTTPException
from models.repair import *
from collections import Counter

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

prices = {
    Device.phone: 20000,
    Device.laptop: 30000,
    Device.tablet: 25000,
}

@router.get("/", summary="수리 목록 조회", response_model=list[RepairOut])
def get_repairs() -> list[Repair]:
    return repairs

@router.get("/summary", summary="수리 상태 요약 조회")
def get_repair_summary() -> Summary:
    counts = Counter(repair.status for repair in repairs)

    return Summary(
        received=counts[RepairStatus.received],
        repairing=counts[RepairStatus.repairing],
        done=counts[RepairStatus.done]
    )

@router.get("/status/{status}", summary="수리 상태별 조회", response_model=list[RepairOut])
def get_repair_by_status(status: RepairStatus) -> list[Repair]:
    # NOTE: 해당 status 건이 하나도 없더라도 빈 리스트를 반환
    return [repair for repair in repairs if repair.status == status]

@router.get("/{repair_id}", summary="수리 단건 조회", response_model=RepairOut)
def get_repair(repair_id: int) -> Repair:
    for repair in repairs:
        if repair.id == repair_id:
            return repair
        
    raise HTTPException(404, f"{repair_id}번 접수가 없어요")

@router.get("/{repair_id}/bill", summary="수리 단건 작업비 조회")
def get_bill_by_repair_id(repair_id: int) -> Bill:
    # 0. repairs에 repair_id 없으면 404 raise
    repair = next((r for r in repairs if r.id == repair_id), None)

    # NOTE: if not repair은 모든 Falsy 값들(None, False, 0, 빈 문자열, 빈 리스트 등)에 해당 - JS의 if (!repair)과 유사
    # None만 검사하려면 is None 쓰기
    if repair is None: 
        raise HTTPException(404, f"{repair_id}번 접수가 없어요")

    # 1. repair.status != RepairStatus.done 이면 400 raise "아직 수리가 끝나지 않았어요"
    if repair.status != RepairStatus.done:
        raise HTTPException(400, "아직 수리가 끝나지 않았어요")

    # 2. Bill 모델 응답 데이터 만들기
    # 2-1. 디바이스별 작업비 매칭 + repair.part_price 후 반환
    return Bill(
        id=repair.id,
        device=repair.device,
        total=prices[repair.device] + repair.part_price
    )

@router.get("/device/{device}/bills", summary="수리 완료된 기기별 작업비 조회")
def get_bills_by_device(device: Device) -> list[Bill]:
    filtered_repairs = [repair for repair in repairs if repair.device == device and repair.status == RepairStatus.done]

    if not filtered_repairs:
        raise HTTPException(404, f"끝난 {device.value} 수리가 없어요")

    return [Bill(
        id=repair.id,
        device=device,
        total=prices[repair.device] + repair.part_price
    ) for repair in filtered_repairs]