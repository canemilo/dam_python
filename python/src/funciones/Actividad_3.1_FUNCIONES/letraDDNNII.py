def comprobarLetraDNI(dni:str) -> bool:
    letras = "TRWAGMYFPDXBNJZSQVHLCKE"

    numeros = int(dni[0:8])

    letras_usuario = dni[8].upper()

    resto = numeros % 23

    letra_correcta = letras[resto]

    if letras_usuario == letra_correcta:
        return True
    else:
        return False


    



print(comprobarLetraDNI("25734945s"))

