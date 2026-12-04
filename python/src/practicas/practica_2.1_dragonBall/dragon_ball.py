from datos import personajes

def ejercicio1():

    nuevo_personajes = {
    "nombre":"Freezer",
    "raza":"Namek",
    "nivel_pelea":30000000,
    "tecnicas":["hamehame ha","Big Bang Attack"],
    "atributos":{"fuerza":70,"defensa":80,"velocidad":85}
    }
    
    personajes.append(nuevo_personajes)
    
    for personaje in personajes:
        print(personaje)

def ejercicio2():
    for personaje in personajes:
        media = (personaje["atributos"]["fuerza"] + personaje["atributos"]["defensa"] +personaje["atributos"]["velocidad"] / 3 )
        if media > 80:
            print(personaje)
    

def ejercicio3():
    ## creamos suma = 0 para acumular toda la velocidad de los personajes
    suma = 0
    # recorremos la lista y sumamos todas esas velocidades para sacar la media
    for personaje in personajes:
        suma += personaje["atributos"]["velocidad"]
    ### una vez sumado todos los personajes, sacamos media / len(personajes)
    media = suma / len(personajes)
    
    print(f"La media es : {media}")
    ## Una vez que tengamos la media , recorremos la list
    # en un for para sacar los que esten por encima de la media
    for personaje in personajes:
        if personaje["atributos"]["velocidad"] > media:
            print(personaje)
    

def ejercicio4():
    for personaje in personajes:
        if personaje["tecnicas"] == "Big Bang Attack":
            if personaje["atributos"]["fuerza"] + 10 <= 100:
                personaje["atributos"]["fuerza"] + 10
            else:
                personaje["atributos"]["fuerza"] == 100
    
    for personaje in personajes:
        print(personaje["nombre"],personaje["atributos"]["fuerza"])

def ejercicio5():
    elegido = " "
    
    for personaje in personajes:
        if personaje["nombre"] == "Vegeta":
            elegido = personaje["atributos"]["fuerza"]
            # break para salir cuando tengamos al elegido
            break
        
    # En un for , buscamos a quien derrotaria
    for personaje in personajes:
        if personaje["atributos"]["defensa"] < elegido and personaje["nombre"] != "Vegeta":
            print(personaje["nombre"], personaje["atributos"]["defensa"])

def ejercicio6():
        # Modifica la lista original sin perder la referencia
    for personaje in personajes[:]:
        if personaje["raza"] == "Saiyan":
            personajes.remove(personaje)
            print(f"Personaje eliminado '{personaje}")
      
    print("Lista de personajes")      
    for personaje in personajes:
        print(personaje)
    
    
    
    
    pass

