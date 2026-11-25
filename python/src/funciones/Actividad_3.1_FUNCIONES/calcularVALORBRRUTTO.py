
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

    

