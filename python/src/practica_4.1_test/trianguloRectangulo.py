import math



class TrianguloRectangulo:
    def __init__(self,cateto1:float=1.0,cateto2:float=1.0):
        if not isinstance(cateto1,float):
            raise TypeError("Cateto1 debe ser un float ")
        if not isinstance(cateto2,float):
            raise TypeError("Cateto2 debe ser un float ")
        if cateto1 < 0.0:
            raise ValueError("Cateto1 Debe ser mayor a 0.0")
        if cateto2 < 0.0:
            raise ValueError("Cateto2 Debe ser mayor a 0.0")
        self.cateto1=cateto1
        self.cateto2=cateto2



    def calcular_hipotenusa(self) -> float:
        hipotenusa = math.sqrt((self.cateto1 * self.cateto1) + (self.cateto2 * self.cateto2))
        return round(hipotenusa, 2)




    def calcular_area(self)->float:
        area_triangulo = (self.cateto1 * self.cateto2 ) / 2
        return round(area_triangulo,2)
    
    def calcular_perimetro(self) -> float:
        perimetro_triangulo = self.cateto1 + self.cateto2 + self.calcular_hipotenusa()
        return round(perimetro_triangulo, 2)



    def es_isosceles(self)->bool:
        if self.cateto1 == self.cateto2:
            return True
        else:
            return False
