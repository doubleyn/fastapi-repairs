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
> uv run python -c "from models.models import Bill; print(Bill(id=1, device='phone', total=100000))"
id=1 device=<Device.phone: 'phone'> total=100000
"""