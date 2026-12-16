from anexo import series


# def ejercicio1():
#     return [serie["titulo"] for serie in series if "Animación" in serie["generos"]]

# def ejercicio2():
#     return [serie["titulo"] for serie in series if "Fantasía" in serie["generos"] or "Misterio" in serie["generos"]]

# def ejercicio3():
#     return [
#         serie["titulo"]
#         for serie in series
#         if serie["nota"] >= 9 and len(serie["generos"]) >= 3
#     ]

# def ejercicio4():
#     return [
#         (serie["titulo"],serie["nota"])
#         for serie in series
#         for resena in serie["reseñas"]
#         if resena["usuario"] == "Elena"
#     ]
    
    
# def ejercicio5():
#     return [
#         resena["comentario"]
#         for serie in series
#         for resena in serie["reseñas"]
#         if len(resena["comentario"]) > 40
#     ]

# def ejercicio6():
#     return[
#         (f"La serie {serie['titulo']} tiene {len(serie['reseñas'])} reseñas")
#         for serie in series
        
        
#     ]
    
# def ejercicio7():
#     return [
#         (serie["titulo"],resena["comentario"])
#         for serie in series
#         for resena in serie["reseñas"]
#         if resena["nota"] == 10
 
#     ]
    
# def ejercicio8():
#     return [
#        (
#            serie["titulo"],
#            "Obra maestra"
#            if sum(r["nota"] for r in serie["reseñas"]) / len(serie["reseñas"])>=9
#            else "Gran serie",
           
#         )
#         for serie in series
#     ]
    
# def ejercicio9():
#     return [
#         genero
#         for serie in series
#         for genero in serie["generos"]   
        
#     ]
    
    
# def ejercicio10():
#     return[
#         resena["usuario"]
#         for serie in series
#         if "Drama" in serie["generos"]
#         for resena in serie["reseñas"]
#     ]


def ejercicio1():
    return [
        (serie["titulo"]) for serie in series 
        if "Animación" in serie["generos"]
 
    ]
    

def ejercicio2():
    return [
        (serie["titulo"]) for serie in series
        if "Fantasia" in serie["generos"] or "Misterio" 
        in serie["generos"]
    ]
    
def ejercicio3():
    return [
        (serie["titulo"]) for serie in series
        if serie["nota"] >= 9
        and len(serie["generos"]) >= 3 
    ]
    
def ejercicio4():
    return [
        (serie["titulo"],serie["nota"])
        for serie in series
        for resena in serie["reseñas"]
        if resena["usuario"] == "Elena"

    ]
    
    
def ejercicio5():
    return [
        resena["comentario"] 
        for serie in series
        for resena in serie["reseñas"]
        if len(resena["comentario"]) > 40

    ]
    
def ejercicio6():
    return[
        f"La serie {serie['titulo']} tiene {len(serie['reseñas'])} reseñas ]"
        for serie in series
 
    ]
    
    
    
    
def ejercicio7():
    return[
        (serie["titulo"],[resena["comentario"]])
        for serie in series
        for resena in serie["reseñas"]
        if resena["nota"] == 10     
    ]
    
def ejercicio8():
    return [
    (serie["titulo"],
     "Obra Maestra"
     if sum(resena["nota"] for resena in serie["reseñas"]) / len(serie["reseñas"])>=9
     else "Gran serie",

     )
    for serie in series
    
    ]
    
def ejercicio9():
    return [
        genero
        for serie in series
        for genero in serie["generos"]
    ]

def ejercicio10():
    return[
        resena["usuario"]
        for serie in series
        if "Drama" in serie["generos"]
        for resena in serie["reseñas"]
        
    ]
