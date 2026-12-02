from abc import ABC, abstractmethod
import math

class CuerpoGeometrico(ABC):
    @abstractmethod
    def superficie():
        pass
    @abstractmethod
    def volumen():
        pass
    
    
class Cilindro(CuerpoGeometrico):
    def __init__(self,altura:int=1,radio:int=1):
        self.radio=radio
        self.altura=altura
        
    def __str__(self):
        return f"Cilindro(Radio = {self.radio} , Altura = {self.altura})"

    def volumen(self)->float:
        return (math.pi * (self.radio ** 2) * self.altura)
    
    def superficie(self) -> float:
        return (2 * math.pi * self.radio * (self.radio + self.altura))
    
    
class Cubo(CuerpoGeometrico):
    def __init__(self,lado:int=1):
        self.lado=lado
        
    def __str__(self):
        return f"Cubo(Lado = {self.lado})"
    
    def volumen(self) -> int:
        return round(self.lado ** 3)

    def superficie(self) -> int:
        return round(6 * (self.lado ** 2))

    
    