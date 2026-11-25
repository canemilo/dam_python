# def convertirTemperatura(temperaturaInicial: float, origen: str, destino: str) -> float:
#     """Convierte una temperatura entre Celsius (C), Fahrenheit (F) y Kelvin (K).

#     Params:
#         temperaturaInicial (float): Valor numérico de la temperatura.
#         origen (str): Unidad de origen ('C', 'F' o 'K').
#         destino (str): Unidad de destino ('C', 'F' o 'K').

#     Returns:
#         float: Temperatura convertida redondeada a 2 decimales.
#     """
#     # 1. Normalizamos a mayúsculas ANTES de validar
#     origen = origen.upper()
#     destino = destino.upper()

#     # 2. Comprobamos si las unidades de origen/destino son las permitidas
#     if origen not in ["C", "F", "K"] or destino not in ["C", "F", "K"]:
#         raise ValueError("Las unidades posibles solo pueden ser 'C', 'F' o 'K'.")

#     # 3. Modo puente: pasamos todo a Celsius
#     if origen == "C":
#         celsius = temperaturaInicial
#     elif origen == "F":
#         celsius = (temperaturaInicial - 32) * (5 / 9)
#     else:  # origen == "K"
#         celsius = temperaturaInicial - 273.15

#     # 4. Validamos el cero absoluto en un solo lugar (en Celsius)
#     if celsius < -273.15:
#         raise ValueError(
#             f"La temperatura inicial ({temperaturaInicial} {origen}) es inferior al cero absoluto (-273.15 ºC)."
#         )

#     # 5. Si las unidades de origen y destino son iguales, devolvemos directo
#     if origen == destino:
#         return round(temperaturaInicial, 2)

#     # 6. Convertir de Celsius a la unidad de destino
#     if destino == "C":
#         resultado = celsius
#     elif destino == "F":
#         resultado = (celsius * (9 / 5)) + 32
#     else:  # destino == "K"
#         resultado = celsius + 273.15

#     return round(resultado, 2)


# print(convertirTemperatura(10, "c", "f"))  # 50.0












def convertirTemperatura(tempInicial:float,origen:str,destino:str)-> float:
    
    #1. NORMALIZAR MAYUSCULAS
    origen = origen.upper()
    destino = destino.upper()
    ## 2. COMPROBAR SI PARAM DE ENTRADA SALIDA SON LOS PERMITIDOS
    if origen not in ["C","K","F"] or destino not in ["C","K","F"]:
        #LANZAR RAISE EXCEPCION
        raise ValueError("Las unidades posibles solo pueden ser 'C', 'F' o 'K'.")
    
    ### 3. Convertir origen a Celsius para cambiar desde ahi todo
    
    if origen == "C":
        celsius = tempInicial
    elif origen == "F":
        celsius = (tempInicial - 32) * (5 / 9)
    else: # origen == "K":
        celsius = tempInicial - 273.15
        
    # 4. Validar el 0 absoluto
    
    if celsius < -273.15:
        raise ValueError(f"La temperatura inicial ({tempInicial} {origen}) es inferior al cero absoluto (-273.15 ºC).")
    
    
    ##### 5. Si origen == destino --> Calcular YA!
    
    if origen == destino:
        return round(tempInicial,2)
    
    
    ##### 6. Convertir todo el origen(CELSIUS) al destino final
    
    if destino == "C":
        resultado = celsius
    elif destino == "F":
        resultado = (celsius * (9 / 5)) + 32
    else: # destino == "K":
        resultado = celsius + 273.15
        
    return round(resultado,2)


print(convertirTemperatura(5,"f","k"))
        
        
    
    




















