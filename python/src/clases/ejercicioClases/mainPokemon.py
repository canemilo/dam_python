from ejercicioPokemon import PokemonElectrico,PokemonFuego

pikachu = PokemonElectrico("Pikachu",10,100)
charizard = PokemonFuego("Charizard",nivel=12,vida=120,temperatura_llama=920)


print("_-----_-_")

print(pikachu)
print(charizard)

print("\n--- COMBATE ---")

print(pikachu.usar_habilidades(charizard))
print(charizard.usar_habilidades(pikachu))

print(pikachu)
print(charizard)

