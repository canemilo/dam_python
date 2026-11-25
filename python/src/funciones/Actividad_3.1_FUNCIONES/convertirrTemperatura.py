def convertirTemperatura(numero: float, origen: str, destino: str) -> float:
    origen = origen.upper()
    destino = destino.upper()

    unidades_validas = ("C", "K", "F")
    if origen not in unidades_validas or destino not in unidades_validas:
        raise ValueError(f"No existe el cambio: '{origen}' -> '{destino}'")

    if origen == destino:
        return round(numero, 2)

    if origen == "C" and destino == "K":
        resultado = numero + 273.15
    elif origen == "C" and destino == "F":
        resultado = (numero * 9 / 5) + 32
    elif origen == "K" and destino == "C":
        resultado = numero - 273.15
    elif origen == "K" and destino == "F":
        resultado = (numero - 273.15) * 9 / 5 + 32
    elif origen == "F" and destino == "K":
        resultado = (numero - 32) * 5 / 9 + 273.15
    elif origen == "F" and destino == "C":
        resultado = (numero - 32) * 5 / 9

    return round(resultado, 2)


print(convertirTemperatura(10, "C", "K")) 

try:
    print(convertirTemperatura(10,"C","KELVIN"))
except ValueError as e:
    print("ERROR:" , e)