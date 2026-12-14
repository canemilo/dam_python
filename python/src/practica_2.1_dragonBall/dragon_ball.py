from datos import personajes

def ejercicio1():
    nuevo_personaje = {
    "nombre":"Picolo",
     "raza":"Namek",
     "nivel_pelea":70000000,
     "tecnicas":["Galick ho","Patada Voladora"],
     "atributos":{"fuerza":75,"defensa":78,"velocidad":77}
 
    }
    
    personajes.append(nuevo_personaje)
    
    for personaje in personajes:
        print(personaje)
    
def ejercicio2():
    for personaje in personajes:
        media = (personaje["atributos"]["fuerza"] + personaje["atributos"]["defensa"] + personaje["atributos"]["velocidad"]) / 3 
        if media > 80:
            print(personaje)
    
def ejercicio3():
    suma_velocidad = 0
    for personaje in personajes:
        suma_velocidad += personaje["atributos"]["velocidad"]
    
    media = suma_velocidad / len(personajes)
    
    print(f'La media es : {media}')
    for personaje in personajes:
        if personaje["atributos"]["velocidad"] > media:
            print(personaje)


def ejercicio4():
    for personaje in personajes:
        for tecnica in personaje["tecnicas"]:
            if tecnica == "Big Bang Attack":
                if personaje["atributos"]["fuerza"] + 10 <= 100:
                    personaje["atributos"]["fuerza"] += 100
                else:
                    personaje["atributos"]["fuerza"] == 100
                         
                print(personaje["nombre"], personaje["atributos"]["fuerza"])

def ejercicio5():
    fuerza_vegeta = 0
    for personaje in personajes:
        if personaje["nombre"] == "Vegeta":
            fuerza_vegeta = personaje["atributos"]["fuerza"]
            break
    
    for personaje in personajes:
        if personaje["atributos"]["defensa"] < fuerza_vegeta and personaje["nombre"] != "Vegeta":
            print(personaje["nombre"],personaje["atributos"]["defensa"])
    

def ejercicio6():
    for personaje in personajes[:]:
        if personaje["raza"] == "Saiyan":
            personajes.remove(personaje)
            
    print(personajes)
    pass