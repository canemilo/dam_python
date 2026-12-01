'''

math.ceil(x)	Redondea siempre hacia arriba.	5	-4
math.floor(x)	Redondea siempre hacia abajo.	4	-5
math.trunc(x)	Elimina los decimales (corta hacia cero).	4	-4
round(x)	Redondea al entero más cercano (al par más cercano en caso de .5).	4	-4


'''
import math

def calcularValorBruto(precio:float,tipoIva:str)->float:

    tipoIva=tipoIva.upper()

    if tipoIva == "GENERAL":
        porcentaje = 0.21
    elif tipoIva == "REDUCIDO":
        porcentaje = 0.10
    elif tipoIva == "SUPERREDUCIDO":
        porcentaje = 0.04
    else:
        raise ValueError(f"Tipo de iva '{tipoIva}' no disponible")

    iva = precio * porcentaje
    total = precio + iva

    #3 Redondear hacia arriba con 2 decimales
    resultado = math.ceil(total*100)/100

    return resultado


print(calcularValorBruto(1,"REDUCIDO"))

    

