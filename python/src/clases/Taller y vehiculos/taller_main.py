from vehiculos import Scooter2T,Coche


miJog = Scooter2T("9988-JOG", "Yamaha", 1200, 70)
miGolf = Coche("2777-LHH","VW",130000)

print(miJog)
print(miGolf)





print("COSTE REVISION")

print()

print(f"coste Revision Scooter: '{miJog.calcular_coste_revision()}'")
print(f"Kilometros Scooter : '{miJog.kilometros}' ")
print(f"coste Revision Coche: '{miGolf.calcular_coste_revision()}'")
print(f"Kilometros Coche : '{miGolf.kilometros}' ")


print("COSTE REVISION Scooter con 300 km mas ")
print("Recorriendo 300 km en scooter...")
miJog.recorrer(300)  # Se llama solo, sin print alrededor
print()
print(f"Kilometros Scooter : '{miJog.kilometros}' ")
print(f"coste Revision Scooter: '{miJog.calcular_coste_revision()}'")


print("Creando nuevo scooter igual que el anterior pero distintos Km")
miJog2 = Scooter2T("9988-JOG", "Yamaha", 1499, 70)
print(miJog2)

print(f"Son iguales los dos scooter ? --> '{miJog == miJog2}'")