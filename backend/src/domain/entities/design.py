from dataclasses import dataclass
from typing import Optional
from uuid import UUID


@dataclass
class Design:
    id: UUID
    name: str
    stl_path: str
    estimated_weight_gr: float
    estimated_time_minutes: int
    version: str = "1.0"