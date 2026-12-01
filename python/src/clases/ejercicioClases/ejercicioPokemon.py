from abc import ABC, abstractmethod

class Combatiente(ABC):
    @abstractmethod
    def usar_habilidades(self, objetivo):
        pass
    
    @abstractmethod
    def calcular_poder(self) -> int:
        pass


class Pokemon(Combatiente):
    def __init__(self, nombre: str, nivel: int, vida: int):
        if nivel < 1:
            raise ValueError("El nivel debe ser al menos 1")
        if vida <= 0:
            raise ValueError("La vida debe ser mayor a 0")
            
        self.nombre = nombre
        self.nivel = nivel
        self.vida = vida
        
    def recibir_danos(self, cantidad: int):
        if cantidad <= 0:
            raise ValueError("La cantidad no puede ser menor o igual a 0")
        self.vida = max(0, self.vida - cantidad)
    
    def calcular_poder(self) -> int:
        return self.nivel * 10
    
    def usar_habilidades(self, objetivo):
        objetivo.recibir_danos(self.calcular_poder())


    def __str__(self):
        return f"Nombre:'{self.nombre}' | Nivel:'{self.nivel}' | VIda:'{self.vida}'"
    
    
    def __eq__(self,otro):
        if not isinstance(otro,Pokemon):
            return False
        else:
            return self.nombre == otro.nombre and self.vida==otro.vida and self.nivel == otro.nivel
        
        
        
class PokemonElectrico(Pokemon):
    
    def usar_habilidades(self, objetivo):
        objetivo.recibir_danos(self.calcular_poder() + 15)    
    
class PokemonFuego(Pokemon):
    def __init__(self, nombre: str, nivel: int, vida: int, temperatura_llama: int):
        super().__init__(nombre, nivel, vida)
        if temperatura_llama <= 0:
            raise ValueError("La temperatura de la llama debe ser mayor que 0")
        self.temperatura_llama = temperatura_llama

    def usar_habilidades(self, objetivo):
        if self.temperatura_llama >= 500:
            self.temperatura_llama -= 100
            objetivo.recibir_danos(self.calcular_poder() * 2)
            print("Habilidad utilizada")
        else:
            super().usar_habilidades(objetivo)
            print("Habilidad utilizada desde el super")
