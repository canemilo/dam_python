from abc import ABC, abstractmethod

class Reparable(ABC):
    @abstractmethod
    def calcular_coste_revision(self) -> float:
        pass
    
    @abstractmethod
    def realizar_mantenimiento(self):
        pass


class Vehiculo(Reparable):
    def __init__(self, matricula: str, marca: str, kilometros: int):
        if len(matricula) == 0:
            raise ValueError("La matrícula debe tener algún carácter")
        if kilometros < 0:
            raise ValueError("Los kilómetros no pueden ser negativos")
            
        self.matricula = matricula
        self.marca = marca
        self.kilometros = kilometros
        
    def recorrer(self, km: int):
        if km <= 0:
            raise ValueError("Los km a recorrer deben ser mayores a 0")
        self.kilometros += km
    
    def calcular_coste_revision(self) -> float:
        return 50.0 + (self.kilometros * 0.02)
    
    def realizar_mantenimiento(self):
        self.kilometros = 0
    
    def __str__(self):
        return f"Matrícula: '{self.matricula}' | Kilómetros: {self.kilometros} | Marca: '{self.marca}'"
    
    def __eq__(self, otro):
        if not isinstance(otro, Vehiculo):
            return False
        return self.matricula == otro.matricula


class Scooter2T(Vehiculo):
    
    def __init__(self, matricula: str, marca: str, kilometros: int,cilindrada:int):
        super().__init__(matricula,marca,kilometros)
        if cilindrada <= 0:
            ValueError("Cilindrada no puede ser menor a 0")
        
        self.cilindrada=cilindrada
        
    def calcular_coste_revision(self)->float:
        if self.cilindrada > 50:
            return super().calcular_coste_revision() + 35
        else:
            return super().calcular_coste_revision()
        
class Coche(Vehiculo):
    
    def calcular_coste_revision(self):
        return super().calcular_coste_revision() * 1.5
    
