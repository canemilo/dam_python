"""
Vamos a crear una función que permita convertir entre diferentes tipos de
divisas.

Crea una función llamada cambiar_divisa que reciba como parámetros una
cantidad de dinero (que puede tener decimales), un string que represente la
divisa en la que está, y otro string que represente la divisa en la que
queramos convertir el dinero. La función devolverá el equivalente en la
segunda divisa del dinero especificado en la primera divisa. Así, la función
cambiar_divisa(10, “euro”, “dolar”) devolverá 10’90 dólares.
Las divisas se escribirán sin tilde y será indiferente que estén en mayúsculas
o minúsculas.
La función permitirá cambiar entre euros, dólares y yenes, y devolverá el
resultado con 3 decimales. A continuación tienes los tipos de cambio entre
estas divisas:


"""

tasas = {
    ("euro", "dolar"): 1.09,
    ("euro", "yen"): 163.38,
    ("dolar", "euro"): 0.92,
    ("dolar", "yen"): 149.67,
    ("yen", "euro"): 0.0061,
    ("yen", "dolar"): 0.0067
}



# 
def cambiarDivisa(cantidad:float,origen:str,destino:str)->float:

    origen=origen.lower()
    destino=destino.lower()

    if origen == destino:
        if origen in ("euro","dolar","yen"):
            return round(cantidad,3)
        
        raise ValueError(f"La divisa '{origen}' no esta en las tasas")

  # 2. comprobar si la pareja origen-destino existe
    if (origen,destino) not in tasas:
        print(tasas)
        raise ValueError(f"La divisa '{origen}' no puede cambiarse a '{destino}'")

    resultado = cantidad * tasas[(origen,destino)]

    return round(resultado,3)


print(cambiarDivisa(1,"euro","dolar"))

try:
    print(cambiarDivisa(1,"euro","peso"))
except ValueError as es:
    print(f"Error : ", es)
