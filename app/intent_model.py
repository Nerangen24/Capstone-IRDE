from pydantic import BaseModel, Field
from typing import List
from datetime import datetime


class ResourceIntent(BaseModel):
    resource_id: str
    allowed_runtime_hours: int
    expected_cpu_utilization: str
    allowed_regions: List[str]
    approved_at: datetime = Field(default_factory=datetime.utcnow)
