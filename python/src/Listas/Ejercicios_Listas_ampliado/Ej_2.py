from dam_python.python.src.Listas.Ejercicios_Listas_ampliado.anexo import series
#2. Muestra los títulos de las series que sean de Fantasía o Misterio.
listas = [
    s["titulo"]
    for s in series
    if "Fantasía" in s["generos"] or "Misterio" in s["generos"]
]

print(listas)