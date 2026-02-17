from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional
from uuid import UUID

from manager3d.backend.src.domain.entities.design import Design
from manager3d.backend.src.domain.entities.material import Material
from manager3d.backend.src.domain.entities.printer import Printer


@dataclass
class PostProcessing:
    id: UUID
    type: str  # Lijado, Pintura, etc.
    hourly_labor_cost: float
    extra_material_costs: float
    estimated_time_hours: float

    def calculate_cost(self) -> float:
        return (self.hourly_labor_cost * self.estimated_time_hours) + self.extra_material_costs

@dataclass
class PrintJob:
    id: UUID
    printer: Printer
    design: Design
    material: Material
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    result: Optional[str] = None  # exito, fallo
    
    # Estos campos se suelen "congelar" al momento de la impresión
    material_consumed: float = 0.0
    impression_time: int = 0

    calculated_energy_cost: float = 0.0
    calculated_material_cost: float = 0.0
    kwh_consumed: float = 0.0

    def calculate_material_cost(self, material: Material) -> float:
        return self.material_consumed * material.cost_per_gram

    def calculate_kwh_consumption(self, vatios_printer: float) -> float:
        """Calcula los kWh basados en el tiempo real de impresión."""
        horas = self.impression_time / 60
        self.kwh_consumed = (vatios_printer * horas) / 1000
        return self.kwh_consumed
    


@dataclass
class Project:
    id: UUID
    cliente: str
    print_jobs: List[PrintJob] = field(default_factory=list)
    post_processes: List[PostProcessing] = field(default_factory=list)
    sales_price: float = 0.0
    creation_date: datetime = field(default_factory=datetime.now)

    def calculate_total_cost(self, materials: dict, printers: dict) -> float:
        """
        Calcula el coste total sumando impresiones y post-procesado.
        Requiere diccionarios de consulta para obtener precios actuales de materiales/máquinas.
        """
        total = 0.0
        # Sumar costes de impresión
        for job in self.print_jobs:
            material = materials.get(job.material)
            printer = printers.get(job.printer)
            
            if material:
                total += job.calculate_material_cost(material)
            if printer:
                total += (job.impression_time / 60) * printer.coste_hora_amortizacion
            
            total += job.calculated_energy_cost
            
        # Sumar costes de post-procesado
        for post in self.post_processes:
            total += post.calculate_cost()
            
        return total

    def obtain_profit_margin(self, materiales_dict: dict, impresoras_dict: dict) -> float:
        coste = self.calculate_total_cost(materiales_dict, impresoras_dict)
        return self.sales_price - coste