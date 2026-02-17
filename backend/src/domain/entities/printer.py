from dataclasses import dataclass
from enum import Enum
from uuid import UUID

class PrinterStatus(Enum):
    IDLE = "idle"
    PRINTING = "printing"
    ERROR = "error"


@dataclass
class Printer:
    id: UUID
    name: str
    model: str
    price: float
    impression_volume: dict  # {"x": float, "y": float, "z": float}
    type: str = "FDM"
    nozzle: float = 0.4
    cost_hour_amortization: float = 0.0
    status: PrinterStatus = PrinterStatus.IDLE