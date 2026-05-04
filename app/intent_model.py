from pydantic import BaseModel, Field
from typing import List
from datetime import datetime


class ResourceIntent(BaseModel):
    resource_id: str
    expected_runtime_hours: int
    allowed_regions: List[str]
    max_cpu_utilization: int
    approved_at: datetime = Field(default_factory=datetime.utcnow)