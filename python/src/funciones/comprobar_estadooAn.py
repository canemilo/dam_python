
animales = [
    ["Lobo ibérico", "Mamífero", 2500],
    ["Lince ibérico", "Mamífero", 1668],
    ["Quebrantahuesos", "Ave", 2000],
    ["Oso pardo", "Mamífero", 500]
]
#     for nombre,tipo,ejemplares in animales:
#         if nombre.lower() == especie.lower():
#             if ejemplares == 0:
#                 return "Extinto"
#             elif ejemplares <= 500:
#                 return "En peligro critico"
#             elif ejemplares <= 2000:
#                 return "En peligro"
#             else:
#                 return "Amenazado"
#     raise ValueError(f"La especia '{especie}' no estaba en la lista")


# print(comprobar_estado("oso pardo"))

def comprobar_estado(nombre:str):
    for tipo,especie,ejemplares in animales:
        if nombre.lower() == tipo.lower():
            if ejemplares == 0:
                return "EXTINTO"
            elif ejemplares <= 500:
                return "En Peligro critico"
            elif ejemplares <= 2000:
                return "En peligro"
            else:
                return " AMENAZADO "
            
    raise ValueError(f"Especie no permitida : '{nombre}'")
    
    
    
<<<<<<< HEAD
try:
    print(comprobar_estado("oso "))
except ValueError as e:
    print("ERROR" , e)
=======
    
print(comprobar_estado("oso pardo"))

def comprobar_estado_2(nombre:str):
    for tipo2,especie2,ejemplares2 in animales:
        if nombre.lower() == tipo2.lower():
            if ejemplares2 == 0:
                return "EXTINTO"
            elif ejemplares2 <= 500:
                return "En peligro extincion"
            elif ejemplares2 <=2000:
                return "en peligro"
            else:
                return "AMENAZADO"
            
    raise ValueError(f"Especie no valida '{nombre}'")



print(comprobar_estado_2("oso "))
>>>>>>> b343b205300f3b9158636a38238bc27aeb07cd59
