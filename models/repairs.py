from pydantic import BaseModel, Field
from enum import Enum

class Device(str, Enum):
    phone = "phone"
    laptop = "laptop"
    tablet = "tablet"

class RepairStatus(str, Enum):
    received = "received"
    repairing = "repairing"
    done = "done"

class Repair(BaseModel):
    id: int
    customer: str = Field(description="고객명")
    contact: str = Field(description="연락처")
    device: Device = Field(description="기기종류")
    symptom: str = Field(description="증상")
    status: RepairStatus = Field(description="수리상태")
    part_price: int = Field(description="부품비")

class RepairOut(BaseModel):
    id: int
    customer: str = Field(description="고객명")
    device: Device = Field(description="기기종류")
    symptom: str = Field(description="증상")
    status: RepairStatus = Field(description="수리상태")

class Bill(BaseModel):
    id: int
    device: Device = Field(description="기기종류")
    total: int = Field(description="총액")

"""
> uv run python -c "from models.repairs import Bill; print(Bill(id=1, device='phone', total=100000))"
id=1 device=<Device.phone: 'phone'> total=100000
"""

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