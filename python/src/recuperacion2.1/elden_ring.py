from datos import personajes


def ejercicio1():
    nuevo_personaje = {
    "nombre":"Lola",
     "faccion": "Humano",
     "runas":80000,
     "habilidades":["Hipnosis"],
     "estadisticas":{"vigor":77,"fuerza":70,"destreza":56}

    }

    personajes.append(nuevo_personaje)

    for personaje in personajes:
        print(personaje)


def ejercicio2():
    for personaje in personajes:
        media = (personaje["estadisticas"]["vigor"] + personaje["estadisticas"]["fuerza"] + personaje["estadisticas"]["destreza"] ) / 6
        if media >= 75:
            print(personaje["nombre"], media , personaje["estadisticas"]["vigor"])

def ejercicio3():
    suma = 0
    for personaje in personajes:
        suma += personaje["estadisticas"]["destreza"]

    media = suma / len(personaje)
    print(f"La media es {media}")

    for personaje in personajes:
        if personaje["estadisticas"]["destreza"] > media:
            print(personaje["nombre"],media)


def ejercicio4():
    for personaje in personajes:
        for habilidad in personaje:
            if habilidad == "Danza de la ave acuática":
                if personaje["estadisticas"]["destreza"] + 15 <= 99:
                    personaje["estadisticas"]["destreza"] += 99
                else:
                    personaje["estadisticas"]["destreza"] == 99
                

    for personaje in personajes:
        print(personaje["nombre"],personaje["estadisticas"]["destreza"])
                


def ejercicio5():
    fuerza_elegido = 0
    for personaje in personajes:
        if personaje["nombre"] == "Malania, Espada de Miquella":
            fuerza_elegido = personaje["estadisticas"]["fuerza"]
            break

    for personaje in personajes:
        if personaje["estadisticas"]["vigor"] < fuerza_elegido and personaje["nombre"] != "Malania, Espada de Miquella":
            print(personaje["nombre"],personaje["estadisticas"]["destreza"])


def ejercicio6():
    for personaje in personajes[:]:
        if personaje["faccion"] == "Semidiós":
            personajes.remove(personaje)

    print(personajes)