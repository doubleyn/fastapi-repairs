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
    id: int = Field(description="접수 번호")
    customer: str = Field(description="맡긴 사람")
    contact: str = Field(description="연락처")
    device: Device = Field(description="기기")
    symptom: str = Field(description="증상")
    status: RepairStatus = Field(description="수리 상태")
    part_price: int = Field(description="부품값(원)")

class RepairOut(BaseModel):
    id: int = Field(description="접수 번호")
    customer: str = Field(description="맡긴 사람")
    device: Device = Field(description="기기")
    symptom: str = Field(description="증상")
    status: RepairStatus = Field(description="수리 상태")

class Bill(BaseModel):
    id: int
    device: Device = Field(description="기기")
    total: int = Field(description="총액")

"""
> uv run python -c "from models.repair import Bill; print(Bill(id=1, device='phone', total=100000))"
id=1 device=<Device.phone: 'phone'> total=100000
"""

class Summary(BaseModel):
    received: int = Field(description="접수된 건수")
    repairing: int = Field(description="수리 중인 건수")
    done: int = Field(description="끝난 건수")