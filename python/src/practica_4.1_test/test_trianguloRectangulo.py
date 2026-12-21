import pytest
from trianguloRectangulo import TrianguloRectangulo


## ---------- CONSTRUCTOR  ------------- ##


@pytest.mark.parametrize("cateto1,cateto2,excepcion,mensaje",[

    ("abc",2.0,TypeError,"Cateto1 debe ser un float "),
    (2.0,"bca",TypeError,"Cateto2 debe ser un float "),
    (-1.0,2.0,ValueError,"Cateto1 Debe ser mayor a 0.0"),
    (2.0,-1.0,ValueError,"Cateto2 Debe ser mayor a 0.0"),
])

def test_constructor_trianguloRectangulo_error(cateto1,cateto2,excepcion,mensaje):
    with pytest.raises(excepcion,match=mensaje):
        TrianguloRectangulo(cateto1,cateto2)



def test_constructor_trianguloRectangulo_normal():
    triangulo_rect = TrianguloRectangulo(2.0,2.0)
    assert triangulo_rect.cateto1 == 2.0
    assert triangulo_rect.cateto2 == 2.0

def test_constructor_trianguloRectangulo_defecto():
    triangulo_rect =  TrianguloRectangulo(1.0,1.0)
    assert triangulo_rect.cateto1 == 1.0
    assert triangulo_rect.cateto2 == 1.0




    ## --------------- test Calcular Hipotenusa -------------------- ##

def test_calcular_hipotenusa_exacta():
    triangulo = TrianguloRectangulo(3.0, 4.0)
    assert triangulo.calcular_hipotenusa() == 5.0

def test_calcular_hipotenusa_decimales():
    triangulo = TrianguloRectangulo(2.0, 3.0)
    assert triangulo.calcular_hipotenusa() == 3.61


## --------- test Calcular Area ---------- ##

'''
    def calcular_area(self)->float:
        area_triangulo = (self.cateto1 * self.cateto2 ) / 2
        return round(area_triangulo,2)
'''

def test_calcular_area_exacta():
    triangulo = TrianguloRectangulo(2.0,2.0)
    assert triangulo.calcular_area() == 2.0
    
def test_calcular_area_decimales():
    triangulo = TrianguloRectangulo(2.2,2.2)
    assert triangulo.calcular_area() == 2.42
    
    
## -------- test Calcular Perimetro ---------- ##

'''
    def calcular_perimetro(self) -> float:
        perimetro_triangulo = self.cateto1 + self.cateto2 + self.calcular_hipotenusa()
        return round(perimetro_triangulo, 2)
'''

def test_calcular_perimetro_exacto():
    triangulo = TrianguloRectangulo(3.0, 4.0)
    # 3 + 4 + 5 = 12.0
    assert triangulo.calcular_perimetro() == 12.0

def test_calcular_perimetro_decimales():
    triangulo = TrianguloRectangulo(2.2,2.2)
    assert triangulo.calcular_perimetro() == 7.51