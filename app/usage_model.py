from pydantic import BaseModel, Field
from datetime import date

class UsageSnapshot(BaseModel):
    resource_id: str
    date: date
    runtime_hours: float = Field(..., ge=0)
    avg_cpu_utilization: float = Field(..., ge=0, le=100)
    region: str
