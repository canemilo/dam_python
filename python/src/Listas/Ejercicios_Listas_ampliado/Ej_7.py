from dam_python.python.src.Listas.Ejercicios_Listas_ampliado.anexo import series
#7. Muestra una lista de tuplas (titulo_serie, comentario) para todas las reseñas que
#hayan dado una puntuación de 10.#
lista = [ (s["titulo"], r["comentario"]) 
         for s in series 
            for r in s["reseñas"] 
                if r["nota"] == 10
]

print(lista)