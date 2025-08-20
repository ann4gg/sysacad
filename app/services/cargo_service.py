from app.repositories import CargoRepository
from app import db

class CargoService:
    
    @staticmethod
    def crear_cargo(cargo: Cargo) -> Cargo:
        return CargoRepository.crearCargo(cargo)
    
    @staticmethod
    def buscar_cargo_por_id(id: int) -> Cargo | None:
        return CargoRepository.buscar_cargo_por_id(id)  
    
    @staticmethod
    def listar_cargos() -> list[Cargo]:
        return CargoRepository.listar_cargo()
    
    @staticmethod
    def actualizar_cargo(id: int, cargo: Cargo):
        cargo_existente = CargoRepository.buscar_cargo_por_id(id)
        if not cargo_existente:
            return None
        
    @staticmethod
    def borrar_por_id(id: int): 
        return CategoriaCargoRepository.borrar_por_id(id)