# """
# Vamos a crear una función que permita convertir entre diferentes tipos de
# divisas.

# Crea una función llamada cambiar_divisa que reciba como parámetros una
# cantidad de dinero (que puede tener decimales), un string que represente la
# divisa en la que está, y otro string que represente la divisa en la que
# queramos convertir el dinero. La función devolverá el equivalente en la
# segunda divisa del dinero especificado en la primera divisa. Así, la función
# cambiar_divisa(10, “euro”, “dolar”) devolverá 10’90 dólares.
# Las divisas se escribirán sin tilde y será indiferente que estén en mayúsculas
# o minúsculas.
# La función permitirá cambiar entre euros, dólares y yenes, y devolverá el
# resultado con 3 decimales. A continuación tienes los tipos de cambio entre
# estas divisas:


# """


# tasas = {
#     ("euro","dolar"):1.09,
#     ("euro","yen"):163.38,
#     ("dolar","euro"):0.92,
#     ("dolar","yen"):149.67,
#     ("yen","euro"):0.0061,
#     ("yen","dolar"):0.0067,    
# }

# def cambiar_divisa(cantidad:float,origen:str,destino:str)->float:
#     origen=origen.lower()
#     destino=destino.lower()
    
    
# # 1. Si pide cambiar a la misma divisa (ej. "euro" a "euro")

#     if origen == destino:
#         if origen in ("euro","dolar","yen"):
#             return round(cantidad,3)
#         raise ValueError(f"Divisa '{origen}' no valida : DIVISAS -> '{tasas}'")

# # 2. comprobar si la pareja origen-destino existe
#     if (origen,destino) not in tasas:
#         raise ValueError(f"No se puede convertir de '{origen}' a '{destino}'")
    
    
# # 3. Buscar el multiplicador exacto

#     resultado = cantidad * tasas[(origen, destino)]
#     return round(resultado,3)



# print(cambiar_divisa(1,"euro","dolar"))
# print(cambiar_divisa(1,"euro","yen"))
# print(cambiar_divisa(1,"dolar","yen"))


animales = [
["Lobo ibérico", "Mamífero", 2500],
["Lince ibérico", "Mamífero", 1668],
["Quebrantahuesos", "Ave", 2000],
["Oso pardo", "Mamífero", 500]
]

## pasar lista a diccionario 

animales_dicc = {nombre.lower():{"especie":especie,"ejemplares":ejemplares} for nombre,raza,ejemplares in animales}


def comprobar_estado(nombre):
    clave = nombre.lower() # pasar a minuscula la especie
    #1. comprobar si el nombre esta en el diccionario
    
    if clave not in animales_dicc:
        raise ValueError(f"La especie '{nombre}' no esta en la lista")
    
    #2. acceder 
    
    ejemplares = animales_dicc[clave]["ejemplares"]
    
    
    #3. comprobar opciones
    
    if ejemplares == 0:
        return "EXTINTO"
    elif ejemplares <=500:
        return "EN PELIGRO CRITICO"
    elif ejemplares <=2000:
        return "EN PELIGRO"
    else:
        return "AMENAZADO"
    
raise ValueError(f"La especie '{nombre}' no esta en la lista")


print(comprobar_estado("Lobo iberico"))