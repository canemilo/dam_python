from datos import personajes

def ejercicio1():
    return [
        personaje["nombre"]
        for personaje in personajes
        if personaje["escuderia"] == "Reino Champiñón"
        and personaje["disponible_inicio"] == True
    ]


def ejercicio2():
    return [
        personaje["nombre"]
        for personaje in personajes
        if personaje["escuderia"] == "Tropa Koopa"
        and "Caparazón Azul" in personaje["objetos_favoritos"]
        and "Plátano" in personaje["objetos_favoritos"]
    ]

def ejercicio3():
    return[
        (personaje["nombre"],personaje["escuderia"])
        for personaje in personajes
        if personaje["escuderia"] != "Reino Champiñón"

    ]


def ejercicio4():
    return [
        f"{personaje['nombre']} ({personaje['escuderia']})"
        for personaje in personajes
        if personaje["historial_copas"]["copas_ganadas"] >= 20

    ]

def ejercicio5():
     return[
         (f"{personaje['nombre']},{personaje['velocidad'] * 100} m/s")
         for personaje in personajes
         if personaje["velocidad"] >= 75

     ]


def ejercicio6():
    return [
        favoritos
        for personaje in personajes
        for favoritos in personaje["objetos_favoritos"]



    ]
