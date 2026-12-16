from datos import titanes

# def ejercicio1():
#     nombres = []
#     for titan in titanes:
#         if titan["afiliacion"] == "Cuerpo de Exploracion" and titan["vivo"]:
#             nombres.append(titan["nombre"])
#     return nombres

    
    
# def ejercicio2():
#     nombres2 = []
#     for titan in titanes:
#         if titan["afiliacion"] == "Cuerpo de Exploracion":
#             if "Supervivencia" in titan["habilidades"] and "Sigilo" in titan["habilidades"]:
#                 nombres2.append(titan["nombre"])
#     return nombres2

# def ejercicio3():
#     resultado = []
#     for titan in titanes:
#         if titan["afiliacion"] != "Cuerpo de Exploracion":
#             resultado.append((titan["nombre"], titan["afiliacion"]))
#     return resultado
            

# def ejercicio4():
#     resultado = []
#     for titan in titanes:
#         if titan["registro_combate"]["misiones_completadas"] >= 20:
#             texto = f"{titan['nombre']} ({titan['afiliacion']})"
#             resultado.append(texto)
#     return resultado



# def ejercicio5():
#     resultado = []
#     for titan in titanes:
#         if titan["estatura_m"] >= 1.70:
#             resultado.append((titan["nombre"],titan["estatura_m"]))
            
#     return resultado


# def ejercicio6():
#     resultado = []
#     for titan in titanes:
#         for habilidad in titan["habilidades"]:
#             resultado.append(habilidad)
#     return resultado
    
# def ejercicio7():
#     resultado = []
#     for titan in titanes:
#         registro = titan["registro_combate"]
#         total_titanes = registro["titanes_solo"] + registro["titanes_equipo"]
#         if total_titanes >= 5:
#             resultado.append(titan["nombre"])
#     return resultado

# def ejercicio8():
#     resultado=[]
#     for titan in titanes:
#         # registro de cada titan
#         registro = titan["registro_combate"]
#         # total de cada titan
#         total = registro["titanes_solo"] + registro["titanes_equipo"]
#        # crear diccionario con cada titan
#         personaje_dict = {
#             "nombre":titan["nombre"],
#             "titanes_totales":total
#        } # fuera del personaje, introducimos en lista
#         resultado.append(personaje_dict)
#     return resultado

# def ejercicio9():
#     alturas = [titan["estatura_m"] for titan in titanes]
#     media = sum(alturas) / len(alturas)
#     return round(media,2)


# def ejercicio10():
#     alturas = [titan["estatura_m"] for titan in titanes]
#     media = sum(alturas) / len(alturas)
    
#     resultado = [(titan["nombre"], titan["estatura_m"]) for titan in titanes if titan["estatura_m"] > media]
#     return resultado


def ejercicio1():
    return [
        titan["nombre"]
        for titan in titanes
        if titan["afiliacion"] == "Cuerpo de Exploracion"
        and titan["vivo"] == True
        
        
        
    ]
    
def ejercicio2():
    return[
        titan["nombre"]
        for titan in titanes
        if titan["afiliacion"] == "Cuerpo de Exploracion"
        and "Supervivencia" in titan["habilidades"]
        and "Sigilo" in titan["habilidades"]
        
        
        
    ]

# lista tupla
def ejercicio3():
    return[
        (titan["nombre"],titan["afiliacion"])
        for titan in titanes
        if titan["afiliacion"] != "Cuerpo de Exploracion"
        
        ]
    
def ejercicio4():
    return [
        f"{titan['nombre']} ({titan['afiliacion']})"
        for titan in titanes
        if titan["registro_combate"]["misiones_completadas"] >= 20
    ]

def ejercicio5():
    return[
        (f"{titan['nombre']} {titan['estatura_m'] * 100} cm")
        for titan in titanes
        if titan["estatura_m"] > 1.70

    ]
# lista aplanada
def ejercicio6():
    return [
        habilidad
        for titan in titanes
        for habilidad in titan["habilidades"]
        
    ]
    
    
def ejercicio7():
    return [
        titan["nombre"]
        for titan in titanes
        if (titan["registro_combate"]["titanes_solo"] + titan["registro_combate"]["titanes_equipo"]) >= 5
    ]

# diccionario
def ejercicio8():
    return[
        {
            "nombre": titan["nombre"],
            "titanes_totales": titan["registro_combate"]["titanes_solo"] + titan["registro_combate"]["titanes_equipo"]
            
        }
        for titan in titanes
    ]
    
def ejercicio9():
    alturas = [titan["estatura_m"] for titan in titanes]
    media = sum(alturas) / len(alturas)
    return round(media,2)



def ejercicio10():
    alturas = [titan["estatura_m"] for titan in titanes]
    media = sum(alturas) / len(alturas)
    return [
        (titan["nombre"], titan["estatura_m"])
        for titan in titanes
        if titan["estatura_m"] > media
    ]
