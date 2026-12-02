import math
from abc import ABC, abstractmethod






class Punto:
    def __init__(self,cordenadaX:int=0,cordenadaY:int=0):
        if cordenadaX < -100 or cordenadaX > 100:
            raise ValueError("No debe ser menor a -100 y mayor a 100")
        if cordenadaY < -100 or cordenadaY > 100:
            raise ValueError("No debe ser menor a -100 y mayor a 100")
        self.cordenadaX=cordenadaX
        self.cordenadaY=cordenadaY
        
    def __str__(self):
        return f"Punto({self.cordenadaX},{self.cordenadaY})"
    
    def __eq__(self, otro):
        if not isinstance(otro,Punto):
            return False
        else:
            return self.cordenadaX == otro.cordenadaX and self.cordenadaY == otro.cordenadaY
        
        
class Segmento:
    def __init__(self,puntoA:Punto=(0,0),puntoB:Punto=(1,1)):
        self.puntoA=puntoA
        self.puntoB=puntoB
        
    def longitud (self):
        distX = self.puntoB.cordenadaX - self.puntoA.cordenadaX
        distY = self.puntoB.cordenadaY - self.puntoA.cordenadaY
        return math.sqrt(distX**2 + distY**2)

    def __str__ (self):
        return f"Segmento[{self.puntoA},{self.puntoB}]"


    def __eq__(self, otroSegmento: "Segmento") -> bool:
        if not isinstance(otroSegmento, Segmento):
            return False
        else:
            return True
        # return otroSegmento.puntoA == self.puntoA and otroSegmento.puntoB == self.puntoB

    
    
p1 = Punto(2,2)

p2 = Punto(6,5)

print(p1)
print(p2)

print(f" Son iguales ?  {p1 == p2}")

s1 = Segmento()
print(s1)
s2 = Segmento((2,7),(8,9))
print(s2)
s3 = Segmento(p1,p2)

print(s3.longitud())



print(f"Son iguales los segmentos s1 y s3? : {s1 == s3}")





