from dam_python.python.src.Listas.Ejercicios_Listas_ampliado.anexo import series
#9. Muestra una lista con todos los géneros de todas las series. No importa si hay
#géneros duplicados.
lista = [g for s in series for g in s["generos"]]

print(lista)