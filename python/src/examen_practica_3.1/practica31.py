import math

cambios = {
    ("euro", "dolar"): 1.10,
    ("euro", "libra"): 0.83,
    ("dolar", "euro"): 0.91,
    ("dolar", "libra"): 0.76,
    ("libra", "euro"): 1.20,
    ("lbra", "dolar"): 1.32
}

compañias = {
    ("NVDA","euro"): 156.20,
    ("SONY","euro"): 24.16,
    ("BMW","euro"): 58.12,

}



def convetir_acciones(codigoCompañia:str,numeroAcciones:int,monedaCambio:str) -> float:

    nombre = codigoCompañia.upper()
    
    for codigo,cambio,tipo in compañias:
        clave = monedaCambio.lower()

        if nombre == "NVDA":
            if tipo == "euro":
                resultado = numeroAcciones * compañias[clave]["tipo"]

        elif tipo == "libra":
            resultado = numeroAcciones * compañias[clave]["tipo"]
        else:
            resultado = numeroAcciones * compañias[clave]["tipo"]

    
    if nombre == "SONY":
        if tipo == "euro":
            resultado = numeroAcciones * compañias[clave]["tipo"]
        elif tipo == "libra":
            resultado = numeroAcciones * compañias[clave]["tipo"]
        else:
            resultado = numeroAcciones * compañias[clave]["tipo"]


    if nombre == "BMW":
        if tipo == "euro":
            resultado = numeroAcciones * compañias[clave]["tipo"]
        elif tipo == "libra":
            resultado = numeroAcciones * compañias[clave]["tipo"]
        else:
            resultado = numeroAcciones * compañias[clave]["tipo"]


    return round(resultado,2)


print(convetir_acciones("NVDA",10,"euro"))