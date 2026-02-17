from dataclasses import dataclass
from enum import Enum
from uuid import UUID

class MaterialType(Enum):
    PLA = "PLA"
    PETG = "PETG"
    ABS = "ABS"
    TPU = "TPU"
    ASA = "ASA"

@dataclass
class Material:
    id: UUID
    brand: str
    material_type: MaterialType
    color: str
    price: float
    initial_weight: float  # en gramos
    current_weight: float  # en gramos
    filament_diameter: float = 1.75
    recommended_temp: int = 200

    @property
    def cost_per_gram(self) -> float:
        return self.price / self.initial_weight